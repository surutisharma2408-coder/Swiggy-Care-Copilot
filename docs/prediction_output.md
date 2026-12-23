# Refund Risk Prediction Output

## Objective
Predict the probability of a refund request for an order.

## Risk Categories

| Probability | Risk |
|---|---|
| 0.00 - 0.39 | Low |
| 0.40 - 0.69 | Medium |
| 0.70 - 1.00 | High |

## Output Fields
- refund_probability
- risk_level

## Model
The trained best-performing model is loaded from models/best_model.joblib.

## Status
Prediction functionality is implemented in src/predict.py.
Actual predictions require a successfully trained model.