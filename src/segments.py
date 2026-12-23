import pandas as pd


def assign_segment(row):
    value = row.get("order_value_inr", 0)
    delivery = row.get("delivery_time_minutes", 0)
    rating = row.get("restaurant_rating", 5)

    if pd.notna(value) and value >= 1000:
        return "high_value"
    if pd.notna(delivery) and delivery > 60:
        return "delivery_risk"
    if pd.notna(rating) and rating < 3:
        return "quality_risk"
    return "regular"


def create_segments(df):
    result = df.copy()
    result["customer_segment"] = result.apply(
        assign_segment, axis=1
    )
    return result