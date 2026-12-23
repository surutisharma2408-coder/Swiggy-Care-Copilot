# Swiggy Care Copilot - API Documentation

## Overview
The Swiggy Care Copilot API provides endpoints for
refund risk prediction, policy question answering,
and AI agent interaction.

## Base URL
http://127.0.0.1:8000

## Interactive API Documentation
http://127.0.0.1:8000/docs

## Endpoints

### 1. Health Check
- Method: GET
- Endpoint: /health
- Purpose: Check API service status.

### 2. Refund Risk Prediction
- Method: POST
- Endpoint: /predict/refund
- Input: order_data object
- Output: refund probability and risk level.

### 3. Policy Question Answering
- Method: POST
- Endpoint: /policy/ask
- Input: customer question
- Output: policy-grounded answer and citations.

### 4. AI Agent Chat
- Method: POST
- Endpoint: /agent/chat
- Input: customer message and optional order data.
- Output: agent response and selected tool.

### 5. Available Tools
- Method: GET
- Endpoint: /tools
- Purpose: List available agent tools.

### 6. Project Information
- Method: GET
- Endpoint: /about
- Purpose: Display project capabilities.

## Request Examples

### Policy Question
{
  "question": "What is the refund policy for a delayed order?"
}

### Refund Prediction
{
  "order_data": {
    "order_value_inr": 650,
    "distance_km": 4.5
  }
}

### Agent Chat
{
  "message": "What is the refund policy for my delayed order?"
}

## Error Handling
- 400: Invalid prediction input or prediction failure.
- 500: Internal processing error.
- 503: Required model or policy resource unavailable.

## Technology
- FastAPI
- Pydantic
- Scikit-learn
- Sentence Transformers
- Python

## Deployment
The application is intended to run locally.
No paid cloud service or external API key is required.