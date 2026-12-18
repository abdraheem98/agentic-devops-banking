from pathlib import Path
from datetime import datetime, timezone
import json
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from .data import ROOT, ensure_dataset

MODEL_DIR = ROOT / "models"
MODEL_PATH = MODEL_DIR / "fraud_model.joblib"
METADATA_PATH = MODEL_DIR / "model_metadata.json"
FEATURES = ["amount", "location", "home_location", "average_amount", "amount_to_average_ratio", "hour", "transactions_last_hour"]
NUMERIC = ["amount", "average_amount", "amount_to_average_ratio", "hour", "transactions_last_hour"]
CATEGORICAL = ["location", "home_location"]

def train_model():
    df = ensure_dataset()
    X = df[FEATURES]
    y = df["fraud_label"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    preprocessor = ColumnTransformer([
        ("num", "passthrough", NUMERIC),
        ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL),
    ])
    pipeline = Pipeline([
        ("preprocess", preprocessor),
        ("classifier", RandomForestClassifier(
            n_estimators=140, max_depth=9, min_samples_leaf=3,
            class_weight="balanced", random_state=42
        )),
    ])
    pipeline.fit(X_train, y_train)
    pred = pipeline.predict(X_test)
    probability = pipeline.predict_proba(X_test)[:, 1]
    report = classification_report(y_test, pred, output_dict=True, zero_division=0)
    auc = float(roc_auc_score(y_test, probability))
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipeline, MODEL_PATH)
    metadata = {
        "model_version": "1.0.0",
        "trained_at_utc": datetime.now(timezone.utc).isoformat(),
        "training_rows": int(len(X_train)),
        "test_rows": int(len(X_test)),
        "roc_auc": round(auc, 4),
        "fraud_precision": round(report.get("1", {}).get("precision", 0), 4),
        "fraud_recall": round(report.get("1", {}).get("recall", 0), 4),
        "fraud_f1": round(report.get("1", {}).get("f1-score", 0), 4),
        "confusion_matrix": confusion_matrix(y_test, pred).tolist(),
        "note": "Synthetic educational dataset; metrics are not representative of real banking performance."
    }
    METADATA_PATH.write_text(json.dumps(metadata, indent=2))
    return metadata

def load_model():
    if not MODEL_PATH.exists():
        train_model()
    return joblib.load(MODEL_PATH)

def predict_transaction(payload: dict) -> dict:
    model = load_model()
    row = pd.DataFrame([{
        "amount": float(payload["amount"]),
        "location": str(payload["location"]),
        "home_location": str(payload["home_location"]),
        "average_amount": float(payload["average_amount"]),
        "amount_to_average_ratio": float(payload["amount"]) / max(float(payload["average_amount"]), 1.0),
        "hour": int(payload.get("hour", 12)),
        "transactions_last_hour": int(payload.get("transactions_last_hour", 1)),
    }])
    probability = float(model.predict_proba(row)[0][1])
    risk = "HIGH" if probability >= 0.30 else "MEDIUM" if probability >= 0.15 else "LOW"
    return {
        "fraud_probability": round(probability, 4),
        "risk_level": risk,
        "model_version": "1.0.0",
    }
