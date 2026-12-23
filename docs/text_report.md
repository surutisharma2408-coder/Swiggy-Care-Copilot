# Ticket Classification Report

## Objective
Automatically classify customer support tickets into six categories.

## Supported Categories
1. late_delivery
2. wrong_or_missing_item
3. payment_failure
4. refund_status
5. food_quality
6. app_or_account

## Algorithm
TF-IDF Vectorization with Linear Support Vector Classification.

## Evaluation
The model uses a stratified train-test split.

Metrics:
- Accuracy
- Precision
- Recall
- F1-score

## Model Storage
models/ticket_classifier.joblib

## Results
Actual classification metrics are generated during model training.

## Limitations
The current synthetic ticket descriptions are limited and repetitive.
Performance on these descriptions may not generalize to real customer messages.