"""
Swiggy Care Copilot - Refund Risk Prediction

Loads the registered trained model and aligns incoming
order data with the exact feature columns used during training.
"""

from pathlib import Path

import joblib
import pandas as pd


ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "models" / "best_model.joblib"

_model = None


def load_model():
    global _model

    if _model is None:
        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                "Refund model not found. Train the model first."
            )

        _model = joblib.load(MODEL_PATH)

    return _model


def prepare_input(order_data, model):
    """Align input columns with the trained model."""

    if isinstance(order_data, dict):
        df = pd.DataFrame([order_data])
    elif isinstance(order_data, pd.DataFrame):
        df = order_data.copy()
    else:
        raise ValueError(
            "Order input must be a dictionary or pandas DataFrame."
        )

    if df.empty:
        raise ValueError("Order input cannot be empty.")

    expected_columns = getattr(
        model, "feature_names_in_", None
    )

    if expected_columns is not None:
        df = df.reindex(columns=list(expected_columns))

    return df


def predict_refund_risk(order_data):
    """Return refund probability and risk category."""

    model = load_model()
    df = prepare_input(order_data, model)

    if not hasattr(model, "predict_proba"):
        raise RuntimeError(
            "The registered model does not support probability prediction."
        )

    probabilities = model.predict_proba(df)[0]
    classes = list(model.classes_)

    if 1 not in classes:
        raise RuntimeError(
            "Refund-positive class (1) was not found in model classes."
        )

    refund_probability = float(probabilities[classes.index(1)])

    if refund_probability >= 0.70:
        risk_level = "High"
    elif refund_probability >= 0.40:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return {
        "refund_probability": round(refund_probability, 4),
        "risk_level": risk_level
    }