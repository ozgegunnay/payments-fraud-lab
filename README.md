# payments-fraud-lab

Exploring card payment fraud with open data: SQL, pandas and simple ML, step by step.

This is a personal learning project. It uses **only public datasets**: no company or customer data of any kind.

## Dataset

[Credit Card Fraud Detection (ULB)](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud): 284,807 card transactions made by European cardholders over two days, 492 of them fraud (0.17%). Features `V1`–`V28` are PCA components; `Time`, `Amount` and `Class` (1 = fraud) are raw.

Download `creditcard.csv` from Kaggle and put it in `data/`. The file is not committed (see `.gitignore`).

## Project structure

```
payments-fraud-lab/
├── data/            # raw data (not committed)
├── reports/
│   └── figures/     # generated charts
├── src/
│   └── eda.py       # week 1: first look at the data
├── requirements.txt
└── ROADMAP.md       # weekly plan
```

## How to run

```bash
pip install -r requirements.txt
python src/eda.py
```

## Progress log

| Week | What I added |
|------|--------------|
| 1 | EDA: class imbalance, amount distribution, fraud by hour |

## Notes

- **Week 1:** Fraud is only 0.17% of transactions, so accuracy is a misleading metric here. A model that always says "not fraud" gets 99.8% accuracy. From now on I'll use precision, recall and PR-AUC.
