# Staygenie - Report

## Headline numbers (from results.json, committed slice)
- Dataset: Hotel Booking Demand (Kaggle Jesse Mostipak; Antonio, Almeida, Nunes, Data in Brief Vol 22, Feb 2019)
- Rows: 600 bookings
- Cancellation rate: 0.225
- Test accuracy: 0.86
- Test precision: 0.6857
- Test recall: 0.7059
- Test F1: 0.6957
- Test ROC-AUC: 0.8974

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
6 passed in 3.61s
```
6 tests, all passing.

## Data slice note
This repo commits a real slice of Hotel Booking Demand (600 rows, 9056 bytes). The full dataset is Hotel Booking Demand, https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand. `fetch_data.py` downloads the full file. All headline numbers in this repo are computed from the committed slice.