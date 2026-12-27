# Roadmap: one small step per week

Each week = one file or feature + one commit + one line in the README progress log.

| Week | Task | File | Commit message |
|------|------|------|----------------|
| 1 | First look: class imbalance, amount, fraud by hour | `src/eda.py` | `feat: add EDA script for credit card fraud data` |
| 2 | Same questions in SQL (SQLite) | `src/sql_analysis.py`, `sql/queries.sql` | `feat: answer EDA questions with SQL on SQLite` |
| 3 | Train/test split that keeps the fraud ratio + baseline (always "normal") | `src/split.py` | `feat: add stratified split and naive baseline` |
| 4 | Logistic regression + precision, recall, PR-AUC | `src/train_logreg.py` | `feat: train logistic regression baseline` |
| 5 | Handling imbalance: class weights vs undersampling | `src/imbalance.py` | `feat: compare class weights and undersampling` |
| 6 | Random forest / gradient boosting | `src/train_trees.py` | `feat: add tree-based models` |
| 7 | Threshold tuning: cost of a missed fraud vs a false alarm | `src/threshold.py` | `feat: pick decision threshold by business cost` |
| 8 | Feature importance / which features matter | `src/explain.py` | `feat: add feature importance analysis` |
| 9 | Second dataset: PaySim mobile money (transaction types) | `src/paysim_eda.py` | `feat: add PaySim EDA` |
| 10 | Simple rule engine (e.g. large TRANSFER then CASH_OUT) vs ML | `src/rules.py` | `feat: compare rule-based detection with ML` |
| 11 | Small Streamlit dashboard | `app/dashboard.py` | `feat: add Streamlit dashboard` |
| 12 | Clean up: tests, final README with results | `tests/` | `docs: final results and cleanup` |

Rule: never use any company or customer data. Public datasets only.
