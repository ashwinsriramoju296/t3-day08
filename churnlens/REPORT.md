# Churnlens - Report

## Headline numbers (from results.json)
- Dataset: Telco Customer Churn (Kaggle blastchar, IBM sample)
- Rows: 7043 customers
- Churn rate: 0.2654
- Test accuracy: 0.7712
- Test precision: 0.5884
- Test recall: 0.6167
- Test F1: 0.5884
- Test ROC-AUC: 0.8233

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
6 passed in 4.12s
```
6 tests, all passing.
