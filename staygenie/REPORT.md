# Staygenie - Report

## Headline numbers (from results.json)
- Dataset: Hotel Booking Demand (Kaggle Jesse Mostipak; Antonio, Almeida, Nunes, Data in Brief Vol 22, Feb 2019)
- Rows: 119390 bookings
- Cancellation rate: 0.3704
- Test accuracy: 0.8946
- Test precision: 0.8668
- Test recall: 0.8452
- Test F1: 0.8559
- Test ROC-AUC: 0.9588

## How to run
```
cd staygenie
python demo.py
```
Writes results.json in this folder.

## Tests
```
cd .. && python -m pytest staygenie/tests -q
```
Passing output:
```
......                                                                   [100%]
6 passed in 114.58s
```
6 tests, all passing.
