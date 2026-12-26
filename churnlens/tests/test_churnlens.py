import json
from pathlib import Path

import pandas as pd

from churnlens.model import build_pipeline, load_data, run

ROOT = Path(__file__).resolve().parent.parent


def test_load_data_shape():
    df = load_data()
    assert len(df) == 7043
    assert "Churn" in df.columns
    assert set(df["Churn"].unique()).issubset({0, 1})


def test_total_charges_numeric():
    df = load_data()
    assert pd.api.types.is_numeric_dtype(df["TotalCharges"])
    assert df["TotalCharges"].isna().sum() == 0


def test_churn_rate_reasonable():
    df = load_data()
    rate = df["Churn"].mean()
    assert 0.2 < rate < 0.4


def test_pipeline_builds():
    df = load_data()
    pipe, X, y = build_pipeline(df)
    assert X.shape[0] == len(df)
    assert len(pipe.steps) == 2


def test_train_test_split_stratified():
    df = load_data()
    pipe, X, y = build_pipeline(df)
    from sklearn.model_selection import train_test_split

    _, _, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
    assert abs(y_tr.mean() - y.mean()) < 0.02
    assert abs(y_te.mean() - y.mean()) < 0.02


def test_results_file_written():
    run()
    rp = ROOT / "results.json"
    assert rp.exists()
    data = json.loads(rp.read_text())
    assert "test_roc_auc" in data
    assert data["test_accuracy"] > 0.7
    assert data["n_rows"] == 7043
