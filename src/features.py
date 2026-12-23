import numpy as np
import pandas as pd


def create_features(df):
    df = df.copy()

    if "order_value_inr" in df.columns:
        df["order_value_log"] = np.log1p(
            df["order_value_inr"].clip(lower=0)
        )

    if "delivery_time_minutes" in df.columns:
        df["delivery_delay"] = (
            df["delivery_time_minutes"] > 45
        ).astype(int)

    if "restaurant_rating" in df.columns:
        df["low_rating"] = (
            df["restaurant_rating"] < 3
        ).astype(int)

    if "distance_km" in df.columns:
        df["distance_log"] = np.log1p(
            df["distance_km"].clip(lower=0)
        )

    return df


if __name__ == "__main__":
    from pathlib import Path

    root = Path(__file__).resolve().parent.parent
    source = root / "data" / "processed" / "orders_clean.csv"
    output = root / "data" / "processed" / "orders_features.csv"

    df = pd.read_csv(source)
    df = create_features(df)
    df.to_csv(output, index=False)

    print("Feature engineering completed.")
    print(f"Saved: {output}")