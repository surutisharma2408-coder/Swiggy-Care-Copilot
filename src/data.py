from pathlib import Path
import pandas as pd
import json

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
DOCS = ROOT / "docs"


def audit_data(df, name):
    return {
        "dataset": name,
        "rows": int(len(df)),
        "columns": int(len(df.columns)),
        "duplicate_rows": int(df.duplicated().sum()),
        "missing_values": {
            k: int(v) for k, v in df.isnull().sum().items() if v > 0
        },
        "column_types": {
            k: str(v) for k, v in df.dtypes.items()
        }
    }


def clean_data(df):
    df = df.drop_duplicates().copy()

    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            median = df[col].median()
            if pd.notna(median):
                df[col] = df[col].fillna(median)
        else:
            df[col] = df[col].fillna("unknown")

    return df


def main():
    PROCESSED.mkdir(parents=True, exist_ok=True)
    DOCS.mkdir(parents=True, exist_ok=True)

    orders = pd.read_csv(RAW / "orders.csv")
    tickets = pd.read_csv(RAW / "tickets.csv")

    audit = {
        "orders": audit_data(orders, "orders"),
        "tickets": audit_data(tickets, "tickets")
    }

    orders_clean = clean_data(orders)
    tickets_clean = clean_data(tickets)

    orders_clean.to_csv(PROCESSED / "orders_clean.csv", index=False)
    tickets_clean.to_csv(PROCESSED / "tickets_clean.csv", index=False)

    with open(DOCS / "data_audit.md", "w", encoding="utf-8") as f:
        f.write("# Data Audit Report\n\n")
        f.write("## Orders Dataset\n")
        f.write("```json\n")
        f.write(json.dumps(audit["orders"], indent=2))
        f.write("\n```\n\n")
        f.write("## Tickets Dataset\n")
        f.write("```json\n")
        f.write(json.dumps(audit["tickets"], indent=2))
        f.write("\n```\n")

    print("Data cleaning completed.")
    print("Processed files saved in data/processed/")
    print("Audit report saved in docs/data_audit.md")


if __name__ == "__main__":
    main()