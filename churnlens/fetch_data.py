"""Download the full Telco Customer Churn dataset.

Usage:
    python fetch_data.py
"""
import gzip
import urllib.request
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"
URL = "https://raw.githubusercontent.com/blastchar/telco-customer-churn/master/WA_Fn-UseC_-Telco-Customer-Churn.csv"
SOURCE = "Telco Customer Churn (Kaggle blastchar, IBM sample)"
LICENCE = "CC BY 4.0 (Kaggle dataset terms); see https://www.kaggle.com/datasets/blastchar/telco-customer-churn"

print("Source:", SOURCE)
print("Licence:", LICENCE)
print("Downloading:", URL)

DATA_DIR.mkdir(parents=True, exist_ok=True)
with urllib.request.urlopen(URL) as resp:
    raw = resp.read()
out = DATA_DIR / "telco.csv.gz"
with gzip.open(out, "wb") as f:
    f.write(raw)
print("Wrote", out, len(raw), "bytes")
print("Done.")