from pathlib import Path
import json
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent.parent
MODEL_DIR = ROOT / "models"
REGISTRY_PATH = MODEL_DIR / "model_metadata.json"


def register_model(
    model_name,
    model_file,
    metrics,
    version="1.0"
):
    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    registry = {
        "project": "Swiggy Care Copilot",
        "model_name": model_name,
        "model_file": model_file,
        "version": version,
        "metrics": metrics,
        "registered_at": datetime.now(
            timezone.utc
        ).isoformat()
    }

    with open(REGISTRY_PATH, "w", encoding="utf-8") as f:
        json.dump(registry, f, indent=4)

    return registry


def get_registered_model():
    if not REGISTRY_PATH.exists():
        return None

    with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
        return json.load(f)