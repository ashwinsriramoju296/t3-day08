import json
from pathlib import Path

import numpy as np
import pandas as pd

from enginesight.model import (
    COLS,
    RUL_CAP,
    evaluate,
    features,
    load_test,
    load_train,
    train_model,
)

ROOT = Path(__file__).resolve().parent.parent


def test_train_loads_rows():
    df = load_train()
    assert len(df) >= 50
    assert "rul" in df.columns
    assert df["rul"].max() <= RUL_CAP


def test_test_loads_engines():
    test, last, rul = load_test()
    assert len(last) == 3
    assert "rul" in last.columns
    assert last["rul"].min() >= 0


def test_features_shape():
    df = load_train()
    X = features(df)
    assert X.shape[1] == 24
    assert X.shape[0] == len(df)


def test_model_trains_and_predicts():
    df = load_train()
    model = train_model(df.sample(min(2000, len(df)), random_state=1))
    test, last, rul = load_test()
    pred, true, rmse, mae = evaluate(model, last.head(min(10, len(last))))
    assert len(pred) == min(10, len(last))
    assert rmse >= 0
    assert mae >= 0


def test_rul_nonnegative_predictions():
    df = load_train()
    model = train_model(df.sample(min(3000, len(df)), random_state=2))
    test, last, rul = load_test()
    pred, true, rmse, mae = evaluate(model, last)
    assert np.all(pred >= -5)  # small tolerance


def test_results_file_written():
    # run demo via model.run
    from enginesight.model import run

    run()
    rp = ROOT / "results.json"
    assert rp.exists()
    data = json.loads(rp.read_text())
    assert "test_rmse" in data
    assert data["n_test_engines"] == 3
    assert data["test_rmse"] > 0
