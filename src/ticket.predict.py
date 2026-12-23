from pathlib import Path
import joblib

ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "models" / "ticket_classifier.joblib"

_model = None


def load_ticket_model():
    global _model

    if _model is None:
        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                "Ticket model not found. Train it first."
            )
        _model = joblib.load(MODEL_PATH)

    return _model


def predict_ticket_category(ticket_text):
    model = load_ticket_model()

    category = model.predict([ticket_text])[0]

    return {
        "ticket_text": ticket_text,
        "predicted_category": str(category)
    }