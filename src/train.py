from pathlib import Path
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score
)

from model_registry import register_model

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "processed" / "orders_clean.csv"
MODEL_DIR = ROOT / "models"
DOCS_DIR = ROOT / "docs"

TARGET = "refund_requested"


def train_model():
    MODEL_DIR.mkdir(exist_ok=True)
    DOCS_DIR.mkdir(exist_ok=True)

    df = pd.read_csv(DATA_PATH)

    if TARGET not in df.columns:
        raise ValueError(f"Target column {TARGET} missing.")

    y = df[TARGET].astype(int)

    # Exclude target, identifiers and direct label leakage.
    drop_cols = [
        TARGET, "order_id", "customer_id",
        "refund_amount", "refund_status", "refund_reason",
        "delivery_time_minutes", "restaurant_rating",
        "order_status"
    ]

    X = df.drop(columns=drop_cols, errors="ignore")

    categorical = X.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    numerical = X.select_dtypes(
        include=["number", "bool"]
    ).columns.tolist()

    transformers = []

    if numerical:
        transformers.append((
            "num",
            Pipeline([
                ("imputer", SimpleImputer(strategy="median")),
                ("scaler", StandardScaler())
            ]),
            numerical
        ))

    if categorical:
        transformers.append((
            "cat",
            Pipeline([
                ("imputer", SimpleImputer(strategy="most_frequent")),
                ("onehot", OneHotEncoder(handle_unknown="ignore"))
            ]),
            categorical
        ))

    preprocessor = ColumnTransformer(transformers)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    candidates = {
        "Logistic Regression": LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        ),
        "Random Forest": RandomForestClassifier(
            n_estimators=200,
            max_depth=12,
            class_weight="balanced",
            random_state=42,
            n_jobs=-1
        )
    }

    results = {}
    best_model = None
    best_name = None
    best_auc = -1

    for name, classifier in candidates.items():
        pipeline = Pipeline([
            ("preprocessor", preprocessor),
            ("classifier", classifier)
        ])

        pipeline.fit(X_train, y_train)

        pred = pipeline.predict(X_test)
        prob = pipeline.predict_proba(X_test)[:, 1]

        metrics = {
            "accuracy": float(accuracy_score(y_test, pred)),
            "precision": float(precision_score(
                y_test, pred, zero_division=0
            )),
            "recall": float(recall_score(
                y_test, pred, zero_division=0
            )),
            "f1_score": float(f1_score(
                y_test, pred, zero_division=0
            )),
            "roc_auc": float(roc_auc_score(y_test, prob))
        }

        results[name] = metrics

        if metrics["roc_auc"] > best_auc:
            best_auc = metrics["roc_auc"]
            best_name = name
            best_model = pipeline

    model_file = "best_model.joblib"
    joblib.dump(best_model, MODEL_DIR / model_file)

    # Backward-compatible filename used by earlier project code.
    joblib.dump(best_model, MODEL_DIR / "random_forest.joblib")

    register_model(
        model_name=best_name,
        model_file=model_file,
        metrics=results[best_name]
    )

    with open(
        DOCS_DIR / "modelling_report.md",
        "w",
        encoding="utf-8"
    ) as f:
        f.write("# Refund Risk Modelling Report\n\n")
        f.write(f"Selected model: **{best_name}**\n\n")
        f.write("| Model | Accuracy | Precision | Recall | F1 | ROC-AUC |\n")
        f.write("|---|---:|---:|---:|---:|---:|\n")

        for name, m in results.items():
            f.write(
                f"| {name} | {m['accuracy']:.4f} | "
                f"{m['precision']:.4f} | {m['recall']:.4f} | "
                f"{m['f1_score']:.4f} | {m['roc_auc']:.4f} |\n"
            )

    print("Training and model registration code ready.")
    print("Selected model:", best_name)


if __name__ == "__main__":
    train_model()