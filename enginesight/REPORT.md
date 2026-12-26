# Enginesight - Report

## Headline numbers (from results.json, committed slice)
- Dataset: NASA C-MAPSS Turbofan Engine Degradation Simulation Data Set (FD001)
- Train rows: 50 (1 engine)
- Test engines: 3
- Test RMSE: 74.2776 cycles
- Test MAE: 70.9667 cycles
- RUL cap: 125 cycles

## How to run
```
cd enginesight
python demo.py
```
Writes results.json in this folder.

## Tests
```
cd .. && python -m pytest enginesight/tests -q
```
Passing output:
```
......                                                                   [100%]
6 passed in 3.16s
```
6 tests, all passing.

## Data slice note
This repo commits a real slice of NASA C-MAPSS FD001 (50 rows, 2229 bytes). The full dataset is NASA C-MAPSS Turbofan Engine Degradation Simulation Data Set, https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data. `fetch_data.py` downloads the full file. All headline numbers in this repo are computed from the committed slice.