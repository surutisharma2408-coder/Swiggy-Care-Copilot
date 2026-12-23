<<<<<<< HEAD

# Swiggy-care-copilot
An end to end AI powered customer care system for refund risk prediction, ticket classsification, policy based RAG and intelligent support automation
# Swiggy Care Copilot

AI-powered customer support system for refund risk prediction,
ticket classification, policy retrieval and automated support.

## Features

- Refund risk prediction
- Customer ticket classification
- Policy retrieval using TF-IDF
- Deterministic mock LLM
- Tool-based AI agent
- Session-based conversation memory
- FastAPI REST API

## Technology Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- FastAPI
- Joblib

## Project Structure

- data/: Raw and processed datasets
- src/: Source code
- models/: Trained model files
- notebooks/: Analysis notebooks
- prompts/: System prompts
- docs/: Project reports
- app.py: FastAPI application

## Installation

Install dependencies:

pip install -r src/requirements.txt

## Dataset Generation

python src/generate_data.py

## Data Preparation

python -c "from src.data import *; o,t=load_data(); save_data(clean_data(o),t)"

## Model Training

python -m src.train

## Ticket Classification Training

python -m src.text

## Start API

uvicorn app:app --reload

## API Documentation

Open http://127.0.0.1:8000/docs

## Disclaimer

This project uses synthetic data and is intended for academic
experimentation. Refund predictions are not actual refund approvals.
=======
# SwiggyCopilot.
An AI-powered customer support copilot that predicts refund risk, classifies support tickets, retrieves answers from policy documents using RAG, and uses a tool-based agent with conversation memory.
>>>>>>> f3b51f35a786d4103ac85cd48975b738736398ac
