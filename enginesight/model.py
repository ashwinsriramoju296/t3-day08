"""Engine health observability model for turbofan engines (NASA C-MAPSS FD001)."""
import json
import os
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

DATA_DIR = Path(__file__).resolve().parent / "data"
RESULTS_PATH = Path(__file__).resolve().parent / "results.json"

COLS = ["unit", "cycle", "op1", "op2", "op3"] + [f"s{i}" for i in range(1, 22)]
RUL_CAP = 125


def load_train():
    df = pd.read_csv(DATA_DIR / "train_FD001.txt.gz", sep=r"\s+", header=None, names=COLS)
    max_cycle = df.groupby("unit")["cycle"].max().rename("max_cycle")
    df = df.merge(max_cycle, on="unit")
    df["rul"] = (df["max_cycle"] - df["cycle"]).clip(upper=RUL_CAP)
    return df


def load_test():
    test = pd.read_csv(DATA_DIR / "test_FD001.txt.gz", sep=r"\s+", header=None, names=COLS)
    rul = pd.read_csv(DATA_DIR / "RUL_FD001.txt.gz", sep=r"\s+", header=None, names=["rul"])
    rul["unit"] = range(1, len(rul) + 1)
    last = test.sort_values("cycle").groupby("unit").tail(1).reset_index(drop=True)
    last = last.merge(rul, on="unit")
    return test, last, rul


def features(df):
    return df[["op1", "op2", "op3"] + [f"s{i}" for i in range(1, 22)]]


def train_model(df):
    X = features(df)
    y = df["rul"]
    model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
    model.fit(X, y)
    return model


def evaluate(model, last):
    X = features(last)
    pred = model.predict(X)
    true = last["rul"].to_numpy()
    rmse = float(np.sqrt(mean_squared_error(true, pred)))
    mae = float(mean_absolute_error(true, pred))
    return pred, true, rmse, mae


def run():
    train_df = load_train()
    test_df, last_df, rul_df = load_test()
    model = train_model(train_df)
    pred, true, rmse, mae = evaluate(model, last_df)
    result = {
        "dataset": "NASA C-MAPSS Turbofan Engine Degradation Simulation Data Set (FD001)",
        "n_train_rows": int(len(train_df)),
        "n_train_engines": int(train_df["unit"].nunique()),
        "n_test_engines": int(len(last_df)),
        "rul_cap": RUL_CAP,
        "model": "RandomForestRegressor(n_estimators=100)",
        "test_rmse": round(rmse, 4),
        "test_mae": round(mae, 4),
        "sample_predictions": [
            {"engine": int(last_df.iloc[i]["unit"]), "predicted_rul": round(float(pred[i]), 2), "true_rul": int(true[i])}
            for i in range(min(5, len(pred)))
        ],
    }
    with open(RESULTS_PATH, "w") as f:
        json.dump(result, f, indent=2)
    print("Enginesight: turbofan RUL prediction (FD001)")
    print(f"  train rows: {result['n_train_rows']}  train engines: {result['n_train_engines']}")
    print(f"  test engines: {result['n_test_engines']}")
    print(f"  test RMSE: {result['test_rmse']}")
    print(f"  test MAE:  {result['test_mae']}")
    return result


if __name__ == "__main__":
    run()
