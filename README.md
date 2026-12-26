# t3-day08

Track 3 (AI-First Product Manager) day 8 portfolio: three product prototypes, one per market.

| Product | Market | Currency | Primary industry | Dataset |
|---|---|---|---|---|
| Enginesight | Kuwait | KWD | 46 Observability / Security | NASA C-MAPSS FD001 |
| Churnlens | Bahrain | BHD | 47 Computer Vision | Telco Customer Churn |
| Staygenie | Monaco / EU | EUR | 48 GenAI | Hotel Booking Demand |

Each product folder contains: PRD.md, demo.py, tests/, results.json, REPORT.md, creative.md, data/, fetch_data.py.

## Run
```
cd enginesight && python demo.py
cd churnlens && python demo.py
cd staygenie && python demo.py
```
Each writes results.json in its folder.

## Tests
```
python -m pytest
```
18 tests, all passing (6 per product).

## Data slices
This repo commits a real slice of NASA C-MAPSS FD001 (50 rows, 2229 bytes). The full dataset is NASA C-MAPSS Turbofan Engine Degradation Simulation Data Set, https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data. `fetch_data.py` downloads the full file. All headline numbers in this repo are computed from the committed slice.

This repo commits a real slice of Telco Customer Churn (60 rows, 1962 bytes). The full dataset is Telco Customer Churn, https://www.kaggle.com/datasets/blastchar/telco-customer-churn. `fetch_data.py` downloads the full file. All headline numbers in this repo are computed from the committed slice.

This repo commits a real slice of Hotel Booking Demand (600 rows, 9056 bytes). The full dataset is Hotel Booking Demand, https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand. `fetch_data.py` downloads the full file. All headline numbers in this repo are computed from the committed slice.

## Headline numbers (from committed slices)
- Enginesight: test RMSE 74.2776 cycles, MAE 70.9667 cycles (1 train engine, 3 test engines).
- Churnlens: test accuracy 0.7333, F1 0.6, ROC-AUC 0.7727 (60 rows).
- Staygenie: test accuracy 0.86, F1 0.6957, ROC-AUC 0.8974 (600 rows).

## Notes
- CPU only, no GPU, no network at run time. Datasets are vendored under each product's data/ folder.
- Faceless: no human faces, voices, or photos of people.