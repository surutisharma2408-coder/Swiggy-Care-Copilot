# Data Audit Report

## Project
Swiggy Care Copilot

## Dataset Source
All datasets are synthetically generated for academic and
machine learning experimentation. No real customer information
is used.

## Raw Dataset Files
- orders.csv
- tickets.csv
- policies.md

## Orders Dataset
The current generator creates 4,080 order rows, including
80 duplicated rows.

The dataset includes:
- Order ID
- Customer ID
- Order value
- Delivery time
- Restaurant rating
- Payment method
- Order status
- Distance
- Refund request target

## Tickets Dataset
The generator creates 900 support tickets across six categories.

## Data Quality Issues
- Duplicate order records
- Missing restaurant ratings
- Missing customer identifiers
- Extreme order values

## Audit Actions
1. Identify and remove exact duplicate rows.
2. Inspect missing values.
3. Apply suitable missing-value treatment.
4. Investigate extreme numerical values.
5. Validate data types and target labels.

## Privacy
The dataset is synthetic and does not contain real customer records.

## Limitations
Synthetic data may not represent real-world customer behaviour.