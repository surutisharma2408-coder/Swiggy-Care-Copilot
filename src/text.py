from pathlib import Path
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "raw" / "tickets.csv"
MODEL_DIR = ROOT / "models"
DOCS_DIR = ROOT / "docs"


def train_ticket_classifier():
    MODEL_DIR.mkdir(exist_ok=True)
    DOCS_DIR.mkdir(exist_ok=True)

    df = pd.read_csv(DATA_PATH)

    required = ["ticket_text", "category"]
    for col in required:
        if col not in df.columns:
            raise ValueError(f"Missing column: {col}")

    df = df.dropna(subset=required)
    df["ticket_text"] = df["ticket_text"].astype(str)
    df["category"] = df["category"].astype(str)

    X = df["ticket_text"]
    y = df["category"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    model = Pipeline([
        ("tfidf", TfidfVectorizer(
            ngram_range=(1, 2),
            max_features=10000,
            stop_words="english"
        )),
        ("classifier", LinearSVC(class_weight="balanced"))
    ])

    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    joblib.dump(
        model,
        MODEL_DIR / "ticket_classifier.joblib"
    )

    report = classification_report(
        y_test, predictions, zero_division=0
    )

    matrix = confusion_matrix(
        y_test, predictions,
        labels=model.classes_
    )

    with open(
        DOCS_DIR / "text_report.md",
        "w",
        encoding="utf-8"
    ) as f:
        f.write("# Ticket Classification Report\n\n")
        f.write(f"Accuracy: {accuracy:.4f}\n\n")
        f.write("## Classification Metrics\n\n")
        f.write("```text\n" + report + "\n```\n\n")
        f.write("## Confusion Matrix\n\n")
        f.write("```text\n")
        f.write(str(matrix))
        f.write("\n```\n")

    print("Ticket classifier training code completed.")
    print("Accuracy:", accuracy)


if __name__ == "__main__":
    train_ticket_classifier()