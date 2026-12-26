# Enginesight - Report

## Headline numbers (from results.json)
- Dataset: NASA C-MAPSS Turbofan Engine Degradation Simulation Data Set (FD001)
- Train rows: 20631 (100 engines)
- Test engines: 100
- Test RMSE: 18.1116 cycles
- Test MAE: 13.2036 cycles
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
6 passed in 17.09s
```
6 tests, all passing.
