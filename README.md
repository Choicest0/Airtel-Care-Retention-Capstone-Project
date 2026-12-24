# Airtel Care Retention Capstone Project

A Python-based capstone project analyzing customer care retention data using mock APIs, mock LLM responses, and automated query execution.

## Project Structure

- `data/` — Contains `ticket_store.json` and project datasets
- `generate_data.py` — Script to generate or prepare project data
- `mock_api.py` — Mock API service for testing
- `mock_llm.py` — Mock LLM handler for simulated responses
- `run_queries.py` — Main script to execute project queries
- `requirements.txt` — Python dependencies
- `pytest.ini` — Test configuration

## How to Run

1. **Clone the repository:**

   ```text
   git clone <your-repo-url>
   cd Airtel-Care-Retention-Capstone-Project
  README answers for Part A

A-1. Name the three audit findings that would distort a churn model the most if left alone, and say why, citing values from audit_report.csv (3 to 5 sentences).
A-2. Trade-off. Using the three MAE values, state which imputation you used for monthly_charges_inr, what a wrong choice would have cost in rupees per subscriber, and one situation in which the choice you rejected would be better.
README answers for Part B

B-1. Trade-off. For q07 and q08, say which engine (SQLite, pandas, DuckDB) you would use for a nightly job on 100 million rows and why, citing your measured seconds honestly (they come from a small table). Then state, from q05, the numbers that differ between UNION and UNION ALL (1,501 versus 1,261) and when each is the right one.
B-2. For each of the five failed inserts, say in one line what real mistake the constraint prevented and what would have happened downstream without it.

README answers for Part C

C-1. For each of T1 to T5, write H0, H1, why this test and not another (independent against paired, two groups against more than two, a mean against a count table), and the decision in one plain sentence a care manager would understand.
C-2. Trade-off. From error_rates.csv: what is the Type I error rate you measured at each sample size, what is the power (1 − Type II error rate) at a true mean of 28 hours, and what would it cost, in extra tickets to review, to move from 40 to 160 tickets per study?
C-3. For each of the three charts write the audience, the one-sentence message with its number, and why the chart type fits that message.
C-4. Trade-off. Using outliers.csv, say which rule you would use to send slow tickets for manual review, how many tickets that sends, and what a stricter and a looser rule would cost or miss.
README answers for Part D

D-1. Which columns are leaks and why (what they record, and when, relative to the moment of prediction)? What single check in production would catch a similar column early?
D-2. Trade-off. Using model_comparison.csv (means with their two-standard-deviation ranges, train against cross-validated accuracy), which model would you ship, which two did you reject and for what measured reason, and what does your pick cost (interpretability, speed, risk of overfitting)?
D-3. Trade-off. Using imbalance_comparison.csv: accuracy goes down when recall goes up. Which strategy would you ship for a retention call list, and what does that choice cost?
D-4. Trade-off. Using threshold_table.csv and chosen_threshold.json: how many rupees does choosing the F1-optimal threshold instead of the net-value threshold gain or lose on the 478 test subscribers, and what would change if the contact cost doubled (recompute the net value with the doubled cost over the same 13 thresholds; note that the grid stops at 0.70)?
D-5. Read the coefficients: give two business actions that follow from the signs, each tied to a number in lr_coefficients.csv, and one thing the coefficients do not prove.
README answer

E-4. Trade-off. Compare the two queues: what does the risk-aware order gain (churn rate, lift) and who does it push down (the 17 Low-band tickets of the urgency-only queue)? Under what business condition would you ship the urgency-only queue instead?
