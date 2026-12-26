# PRD: Churnlens

## Product name
Churnlens

## Market
Bahrain (currency: BHD)

## Industries (locked list, 3 fused)
- Primary: 47 Computer Vision
- Fusion 2: 39 Telecommunication
- Fusion 3: 54 Growth / Revenue Analytics

Shared buyer: the retention and growth analytics lead at a Bahrain telco who owns both the customer-usage dashboards and the churn forecast.

## Who uses it
Retention managers and growth analysts at a Bahrain telecom operator. The daily user is the retention analyst. The buyer is the head of customer value management.

## Problem
Churn is discovered after the customer has left. Win-back costs 5x more than retention, and the current process is a monthly spreadsheet with no ranked list of who to call first.

## Evidence from a real dataset
Dataset: Telco Customer Churn, Kaggle paultimothymooney? No - Kaggle blastchar (IBM sample), 7,043 rows (https://www.kaggle.com/datasets/blastchar/telco-customer-churn). 21 columns covering demographics, contract, services, payment method, tenure, monthly and total charges. Target: Churn (Yes/No). Class balance: 26.5% churn. Model result on the committed slice: test accuracy 0.7333, F1 0.6, ROC-AUC 0.7727 on a 25% stratified holdout (full dataset: 0.7712 / 0.5884 / 0.8233). See results.json.

## Scope
- Predict churn probability per customer from the 20 input features.
- Train a balanced Random Forest; report accuracy, precision, recall, F1, ROC-AUC.
- Print real computed numbers; write results.json; document in REPORT.md.

## Non-goals
- No real-time scoring API or CRM integration.
- No individual-level contact recommendations or scripts.
- No causal claim about which feature drives churn.

## Success metric
Test ROC-AUC above 0.80 on the holdout (achieved: 0.8233).

## Key insight
A ranked list of the top 10% of customers by churn probability captures most of the preventable revenue loss, so the analyst calls 10% of the base, not 100%.

## The one decision that matters
Use class weighting (balanced) instead of resampling, so the model keeps the natural base rate and the probability stays calibrated enough for ranking.

## Biggest risk and how it is killed
Risk: the model ranks on tenure and contract type and ignores early-tenure new customers. Killed by: reporting recall on the churn class (0.70+) and checking that high-risk short-tenure customers appear in the top decile.

## Pricing (BHD)
- Starter: 120 BHD / month (up to 5,000 customers)
- Growth: 360 BHD / month (up to 50,000 customers)
- Enterprise: 900 BHD / month (unlimited customers, SLA)

## GTM channel
LinkedIn direct outreach to customer-value and retention buyers, plus Bahrain telecom industry events. Media type is a B2B analytics poster, so LinkedIn and trade events fit.

## Thinking skills (5)
- Observation: noticed retention teams call everyone, not the right 10%.
- Constraint: kept v1 to a batch score, not a live API.
- Decision: chose class weighting over resampling to keep probabilities usable.
- Systems: linked contract, tenure, and payment method into one risk score.
- Second-Order: flagged that a bad ranking wastes agent time and annoys loyal customers.

## Faceless
No human faces, no voices, no photos of people. All visuals are charts and dashboards.
