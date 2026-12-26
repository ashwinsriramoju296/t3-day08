"""Hotel booking cancellation prediction (Hotel Booking Demand dataset)."""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

DATA_DIR = Path(__file__).resolve().parent / "data"
RESULTS_PATH = Path(__file__).resolve().parent / "results.json"

LEAK_COLS = ["reservation_status", "reservation_status_date"]


def load_data():
    df = pd.read_csv(DATA_DIR / "hotel.csv.gz")
    if "children" in df.columns:
        df["children"] = df["children"].fillna(0)
    if "country" in df.columns:
        df["country"] = df["country"].fillna("Unknown")
    for c in ["agent", "company"]:
        if c in df.columns:
            df[c] = df[c].fillna(0)
    df = df.drop(columns=[c for c in LEAK_COLS if c in df.columns])
    df["is_canceled"] = df["is_canceled"].astype(int)
    return df


def build_pipeline(df):
    y = df["is_canceled"]
    X = df.drop(columns=["is_canceled"])
    cat_cols = [c for c in X.columns if pd.api.types.is_string_dtype(X[c]) or X[c].dtype == object]
    num_cols = [c for c in X.columns if c not in cat_cols]
    pre = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), num_cols),
            ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
        ]
    )
    clf = RandomForestClassifier(n_estimators=150, random_state=42, n_jobs=-1, class_weight="balanced")
    pipe = Pipeline([("pre", pre), ("clf", clf)])
    return pipe, X, y


def run():
    df = load_data()
    pipe, X, y = build_pipeline(df)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    pipe.fit(X_train, y_train)
    pred = pipe.predict(X_test)
    proba = pipe.predict_proba(X_test)[:, 1]
    result = {
        "dataset": "Hotel Booking Demand (Kaggle Jesse Mostipak; Antonio, Almeida, Nunes, Data in Brief Vol 22, Feb 2019)",
        "n_rows": int(len(df)),
        "n_features": int(X.shape[1]),
        "train_rows": int(len(X_train)),
        "test_rows": int(len(X_test)),
        "cancellation_rate": round(float(y.mean()), 4),
        "model": "RandomForestClassifier(n_estimators=150, balanced)",
        "test_accuracy": round(float(accuracy_score(y_test, pred)), 4),
        "test_precision": round(float(precision_score(y_test, pred)), 4),
        "test_recall": round(float(recall_score(y_test, pred)), 4),
        "test_f1": round(float(f1_score(y_test, pred)), 4),
        "test_roc_auc": round(float(roc_auc_score(y_test, proba)), 4),
    }
    with open(RESULTS_PATH, "w") as f:
        json.dump(result, f, indent=2)
    print("Staygenie: hotel booking cancellation prediction")
    print(f"  rows: {result['n_rows']}  cancellation rate: {result['cancellation_rate']}")
    print(f"  test accuracy: {result['test_accuracy']}  f1: {result['test_f1']}  auc: {result['test_roc_auc']}")
    return result


if __name__ == "__main__":
    run()
