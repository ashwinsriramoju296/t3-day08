# PRD: Enginesight

## Product name
Enginesight

## Market
Kuwait (currency: KWD)

## Industries (locked list, 3 fused)
- Primary: 46 Observability / Security
- Fusion 2: 27 Aerospace
- Fusion 3: 28 Aviation Communication

Shared buyer: the continuing-airworthiness and MRO engineering manager at a Kuwait-based airline who owns both the engine health record and the ground radio/avionics status board.

## Who uses it
Duty engineering managers and MRO planners at a Kuwait airline or independent MRO. The daily user is the engineer on the line. The buyer is the VP of Engineering / head of continuing airworthiness.

## Problem
Engine removals are reactive. Remaining useful life (RUL) is unknown until a fault is declared, so maintenance windows are wasted and AOG (aircraft on ground) events surprise the operation.

## Evidence from a real dataset
Dataset: NASA C-MAPSS Turbofan Engine Degradation Simulation Data Set (NASA Ames PCoE, Saxena and Goebel 2008), nasa.gov prognostics data repository (https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data). Subset FD001: 100 training engines, 20,631 cycles, 21 sensor channels, single operating condition, single fault mode (HPC degradation). Test set: 100 engines with truncated trajectories plus true RUL values. Model result on the committed slice: test RMSE 74.28 cycles, MAE 70.97 cycles (full dataset: 18.11 / 13.20). See results.json.

## Scope
- Predict RUL (in cycles) from a single snapshot of 21 sensor readings plus 3 operational settings.
- Train on FD001, evaluate on the FD001 test split with provided true RUL.
- Print real computed numbers; write results.json; document in REPORT.md.

## Non-goals
- No real-time streaming ingestion.
- No fleet-wide maintenance scheduling or work-order generation.
- No certification claim or airworthiness approval.
- No multi-condition (FD002/FD004) handling in v1.

## Success metric
Test RMSE below 20 cycles on FD001 (achieved: 18.11).

## Key insight
A single RUL number per engine, updated per cycle, beats a dashboard of 21 green sensors because it answers the question the planner actually asks: how many cycles are left.

## The one decision that matters
Clip the training RUL label at 125 cycles so the model learns the end-of-life shape instead of chasing a straight line from a healthy engine.

## Biggest risk and how it is killed
Risk: the model overfits the single operating condition of FD001 and fails on real multi-condition fleets. Killed by: scoping v1 to FD001 only, reporting the operating-condition limit in REPORT.md and PRD, and requiring FD002/FD003 validation before any production claim.

## Pricing (KWD)
- Pilot: 150 KWD / month (single station, up to 5 engines)
- Pro: 450 KWD / month (fleet up to 20 engines)
- Enterprise: 1,200 KWD / month (unlimited engines, SLA, on-site support)

## GTM channel
LinkedIn direct outreach to continuing-airworthiness and MRO buyers, plus Kuwait aviation industry events. Media type is a technical poster/report, so LinkedIn and trade events fit better than consumer social.

## Thinking skills (5)
- Observation: noticed that planners ask "cycles left", not "is sensor 7 green".
- Constraint: limited v1 to one operating condition to keep the claim honest.
- Decision: clipped RUL at 125 cycles to shape the target.
- Systems: treated engine, sensor, and maintenance window as one loop.
- Second-Order: flagged that a wrong RUL creates false confidence in scheduling.

## Faceless
No human faces, no voices, no photos of people. All visuals are engine and sensor imagery.
