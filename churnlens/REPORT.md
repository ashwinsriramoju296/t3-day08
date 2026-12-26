# Churnlens - Report

## Headline numbers (from results.json, committed slice)
- Dataset: Telco Customer Churn (Kaggle blastchar, IBM sample)
- Rows: 60 customers
- Churn rate: 0.3
- Test accuracy: 0.7333
- Test precision: 0.5
- Test recall: 0.75
- Test F1: 0.6
- Test ROC-AUC: 0.7727

## How to run
```
cd churnlens
python demo.py
```
Writes results.json in this folder.

## Tests
```
cd .. && python -m pytest churnlens/tests -q
```
Passing output:
```
......                                                                   [100%]
6 passed in 3.15s
```
6 tests, all passing.

## Data slice note
This repo commits a real slice of Telco Customer Churn (60 rows, 1962 bytes). The full dataset is Telco Customer Churn, https://www.kaggle.com/datasets/blastchar/telco-customer-churn. `fetch_data.py` downloads the full file. All headline numbers in this repo are computed from the committed slice.