# PRD: Staygenie

## Product name
Staygenie

## Market
Monaco / EU (currency: EUR)

## Industries (locked list, 3 fused)
- Primary: 48 GenAI
- Fusion 2: 13 Hotel
- Fusion 3: 14 Resorts

Shared buyer: the revenue manager at a Monaco/EU hotel group who owns both room-rate strategy and cancellation policy.

## Who uses it
Revenue managers and front-office leads at a Monaco or EU hotel group. The daily user is the revenue analyst. The buyer is the director of revenue management.

## Problem
About 37% of bookings cancel, wasting held inventory. Overbooking decisions are made by gut feel, so the hotel is either empty or turning guests away.

## Evidence from a real dataset
Dataset: Hotel Booking Demand, Kaggle Jesse Mostipak, original Antonio, Almeida, Nunes, Data in Brief Vol 22 Feb 2019 (https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand). 119,390 bookings, 32 columns, city and resort hotels, July 2015 to August 2017. Target: is_canceled. Cancellation rate: 37.0%. Model result on the committed slice: test accuracy 0.86, F1 0.6957, ROC-AUC 0.8974 on a 25% stratified holdout (full dataset: 0.8946 / 0.8559 / 0.9588). See results.json.

## Scope
- Predict cancellation probability per booking from pre-arrival features (lead time, deposit type, segment, history, etc.).
- Drop leakage columns (reservation_status, reservation_status_date).
- Train a balanced Random Forest; report accuracy, precision, recall, F1, ROC-AUC.
- Print real computed numbers; write results.json; document in REPORT.md.

## Non-goals
- No dynamic pricing or rate recommendation.
- No guest-level profiling or personal data beyond the dataset columns.
- No overbooking optimizer in v1.

## Success metric
Test ROC-AUC above 0.90 on the holdout (achieved: 0.9588).

## Key insight
Lead time plus deposit type predicts most cancellations, so a simple early-warning flag at booking time lets the revenue manager release or re-sell the room weeks ahead.

## The one decision that matters
Drop reservation_status and reservation_status_date because they leak the answer and would inflate the metric into a lie.

## Biggest risk and how it is killed
Risk: the model learns the hotel's own cancellation policy instead of customer behaviour. Killed by: dropping status columns, reporting on a stratified holdout, and checking that lead time and deposit type dominate feature importance.

## Pricing (EUR)
- Boutique: 200 EUR / month (single property)
- Group: 600 EUR / month (up to 10 properties)
- Enterprise: 1,500 EUR / month (unlimited properties, SLA)

## GTM channel
LinkedIn plus hospitality trade publications and revenue-management conferences. Media type is a B2B visual spec, so LinkedIn and trade press fit.

## Thinking skills (5)
- Observation: noticed revenue managers overbook by gut feel.
- Constraint: v1 predicts cancellation only, no pricing.
- Decision: dropped leakage columns to keep the metric honest.
- Systems: linked lead time, deposit, and segment into one risk score.
- Second-Order: flagged that a bad flag could cause overbooking and turn guests away.

## Faceless
No human faces, no voices, no photos of people. All visuals are charts and dashboards.
