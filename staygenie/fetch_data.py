"""Download the full Hotel Booking Demand dataset.

Usage:
    python fetch_data.py
"""
import gzip
import urllib.request
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"
URL = "https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-02-11/hotels.csv"
SOURCE = "Hotel Booking Demand (Kaggle Jesse Mostipak; Antonio, Almeida, Nunes, Data in Brief Vol 22, Feb 2019)"
LICENCE = "CC BY 4.0; see https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand"

print("Source:", SOURCE)
print("Licence:", LICENCE)
print("Downloading:", URL)

DATA_DIR.mkdir(parents=True, exist_ok=True)
with urllib.request.urlopen(URL) as resp:
    raw = resp.read()
out = DATA_DIR / "hotel.csv.gz"
with gzip.open(out, "wb") as f:
    f.write(raw)
print("Wrote", out, len(raw), "bytes")
print("Done.")