import csv
import json
from pathlib import Path
from statistics import median

ROOT_DIR = Path(__file__).resolve().parent
RAW_PATH = ROOT_DIR / "data" / "raw_subscribers.csv"
CLEAN_PATH = ROOT_DIR / "data" / "clean_subscribers.csv"
REPORT_PATH = ROOT_DIR / "outputs" / "clean_report.json"


def to_float(val: str):
    if val is None:
        return None
    cleaned = val.strip().replace(",", "")
    if not cleaned:
        return None
    try:
        return float(cleaned)
    except ValueError:
        return None


def normalize_contract(val: str) -> str:
    norm = " ".join((val or "").strip().lower().replace("_", " ").replace("-", " ").split())
    mapping = {
        "month to month": "month-to-month",
        "one year": "one-year",
        "1 year": "one-year",
        "two year": "two-year",
        "2 year": "two-year",
    }
    return mapping.get(norm, norm or "unknown")


def main() -> None:
    with RAW_PATH.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        columns = reader.fieldnames or []
        raw_rows = list(reader)

    # Trim whitespace on string fields and normalize contract casing
    for row in raw_rows:
        for col in columns:
            if row.get(col) is not None:
                row[col] = " ".join(row[col].strip().split())
        if "contract" in row:
            row["contract"] = normalize_contract(row["contract"])

    # Deduplicate exact rows
    seen = set()
    unique_rows = []
    for row in raw_rows:
        key = tuple(row.get(col, "") for col in columns)
        if key not in seen:
            seen.add(key)
            unique_rows.append(row)

    duplicates_removed = len(raw_rows) - len(unique_rows)

    # Compute medians for numeric columns that may have missing values
    numeric_cols = [c for c in ["tenure_months", "monthly_charges_inr", "support_calls_30d"] if c in columns]
    medians = {}
    for col in numeric_cols:
        vals = [to_float(r.get(col, "")) for r in unique_rows]
        vals = [v for v in vals if v is not None]
        medians[col] = round(median(vals), 2) if vals else 0

    filled_counts = {col: 0 for col in ["plan_id"] + numeric_cols + ["cancellation_reason"] if col in columns}

    for row in unique_rows:
        if "plan_id" in row and not row["plan_id"]:
            row["plan_id"] = "UNKNOWN"
            filled_counts["plan_id"] += 1

        for col in numeric_cols:
            if to_float(row.get(col, "")) is None:
                row[col] = str(medians[col])
                filled_counts[col] += 1

        if "cancellation_reason" in row and not row["cancellation_reason"]:
            row["cancellation_reason"] = "N/A"
            filled_counts["cancellation_reason"] += 1

    with CLEAN_PATH.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        writer.writerows(unique_rows)

    report = {
        "raw_rows": len(raw_rows),
        "duplicates_removed": duplicates_removed,
        "clean_rows": len(unique_rows),
        "medians_used": medians,
        "nulls_filled": filled_counts,
    }

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with REPORT_PATH.open("w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print(json.dumps(report, indent=2))
    print(f"\nSaved clean CSV to {CLEAN_PATH}")


if __name__ == "__main__":
    main()
