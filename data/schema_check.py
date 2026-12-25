import csv
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent
OUTPUT_PATH = DATA_DIR.parent / "outputs" / "schema_report.json"


def inspect_csv(path: Path) -> dict:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        columns = reader.fieldnames or []
        rows = list(reader)

    null_counts = {col: 0 for col in columns}
    seen_rows = set()
    duplicates = 0

    for row in rows:
        key = tuple(row.get(col, "") for col in columns)
        if key in seen_rows:
            duplicates += 1
        else:
            seen_rows.add(key)

        for col in columns:
            val = row.get(col)
            if val is None or val.strip() == "":
                null_counts[col] += 1

    return {
        "rows": len(rows),
        "columns": columns,
        "column_count": len(columns),
        "duplicate_rows": duplicates,
        "null_counts": {k: v for k, v in null_counts.items() if v > 0},
    }


def inspect_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    if isinstance(data, list):
        sample_keys = list(data[0].keys()) if data and isinstance(data[0], dict) else []
        return {
            "type": "list",
            "records": len(data),
            "sample_keys": sample_keys,
        }
    elif isinstance(data, dict):
        return {
            "type": "dict",
            "keys": list(data.keys()),
            "key_count": len(data),
        }
    return {"type": type(data).__name__}


def main() -> None:
    report = {"csv_files": {}, "json_files": {}}

    for csv_file in sorted(DATA_DIR.glob("*.csv")):
        info = inspect_csv(csv_file)
        report["csv_files"][csv_file.name] = info
        print(
            f"[CSV] {csv_file.name}: {info['rows']} rows, "
            f"{info['column_count']} cols, {info['duplicate_rows']} dups, "
            f"nulls={info['null_counts'] or 'none'}"
        )

    for json_file in sorted(DATA_DIR.glob("*.json")):
        info = inspect_json(json_file)
        report["json_files"][json_file.name] = info
        print(f"[JSON] {json_file.name}: {info}")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_PATH.open("w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print(f"\nSaved schema report to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()