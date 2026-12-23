from pathlib import Path
import pandas as pd
import json

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed"
DOCS = ROOT / "docs"


def generate_eda():
    orders = pd.read_csv(DATA / "orders_clean.csv")
    tickets = pd.read_csv(DATA / "tickets_clean.csv")

    results = {
        "orders_shape": list(orders.shape),
        "tickets_shape": list(tickets.shape),
        "orders_summary": orders.describe(
            include="all"
        ).fillna("").to_dict(),
        "ticket_categories": (
            tickets["category"].value_counts().to_dict()
            if "category" in tickets.columns else {}
        ),
        "order_status": (
            orders["order_status"].value_counts().to_dict()
            if "order_status" in orders.columns else {}
        )
    }

    DOCS.mkdir(exist_ok=True)

    with open(DOCS / "eda_findings.md", "w", encoding="utf-8") as f:
        f.write("# Exploratory Data Analysis\n\n")
        f.write("## Dataset dimensions\n")
        f.write(f"- Orders: {orders.shape}\n")
        f.write(f"- Tickets: {tickets.shape}\n\n")
        f.write("## Ticket category distribution\n")
        f.write("```json\n")
        f.write(json.dumps(results["ticket_categories"], indent=2))
        f.write("\n```\n\n")
        f.write("## Order status distribution\n")
        f.write("```json\n")
        f.write(json.dumps(results["order_status"], indent=2))
        f.write("\n```\n\n")
        f.write("## Numeric summary\n")
        f.write("```json\n")
        f.write(json.dumps(results["orders_summary"], indent=2, default=str))
        f.write("\n```\n")

    print("EDA report created.")


if __name__ == "__main__":
    generate_eda()