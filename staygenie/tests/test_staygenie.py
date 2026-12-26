import json
from pathlib import Path

import pandas as pd

from staygenie.model import build_pipeline, load_data, run

ROOT = Path(__file__).resolve().parent.parent


def test_load_data_shape():
    df = load_data()
    assert len(df) == 119390
    assert "is_canceled" in df.columns
    assert set(df["is_canceled"].unique()).issubset({0, 1})


def test_no_leakage_columns():
    df = load_data()
    assert "reservation_status" not in df.columns
    assert "reservation_status_date" not in df.columns


def test_missing_handled():
    df = load_data()
    assert df["children"].isna().sum() == 0
    assert df["country"].isna().sum() == 0


def test_pipeline_builds():
    df = load_data()
    pipe, X, y = build_pipeline(df)
    assert X.shape[0] == len(df)
    assert len(pipe.steps) == 2


def test_cancellation_rate_reasonable():
    df = load_data()
    rate = df["is_canceled"].mean()
    assert 0.2 < rate < 0.6


def test_results_file_written():
    run()
    rp = ROOT / "results.json"
    assert rp.exists()
    data = json.loads(rp.read_text())
    assert "test_roc_auc" in data
    assert data["test_accuracy"] > 0.7
    assert data["n_rows"] == 119390
