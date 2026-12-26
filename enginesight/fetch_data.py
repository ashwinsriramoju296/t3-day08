"""Download the full NASA C-MAPSS dataset and prepare FD001 files.

Usage:
    python fetch_data.py
"""
import gzip
import io
import shutil
import urllib.request
import zipfile
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"
URL = "https://phm-datasets.s3.amazonaws.com/NASA/6.+Turbofan+Engine+Degradation+Simulation+Data+Set.zip"
SOURCE = "NASA C-MAPSS Turbofan Engine Degradation Simulation Data Set (NASA Ames PCoE; Saxena and Goebel, 2008)"
LICENCE = "Public domain (US Government work); see https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data"

print("Source:", SOURCE)
print("Licence:", LICENCE)
print("Downloading:", URL)

DATA_DIR.mkdir(parents=True, exist_ok=True)
with urllib.request.urlopen(URL) as resp:
    z = zipfile.ZipFile(io.BytesIO(resp.read()))
names = {n.lower(): n for n in z.namelist()}
for stem in ("train_FD001.txt", "test_FD001.txt", "RUL_FD001.txt"):
    match = None
    for key, orig in names.items():
        if key.endswith(stem.lower()):
            match = orig
            break
    if match is None:
        raise FileNotFoundError(stem)
    raw = z.read(match)
    out = DATA_DIR / (stem + ".gz")
    with gzip.open(out, "wb") as f:
        f.write(raw)
    print("Wrote", out, len(raw), "bytes")

print("Done. Full FD001 files are now in", DATA_DIR)