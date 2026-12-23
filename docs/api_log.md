# API Documentation and Log

## Application
Swiggy Care Copilot

## Framework
FastAPI

## Endpoints

### GET /
Returns application information.

### POST /predict
Predicts refund risk using order information.

### POST /classify
Classifies a customer support ticket.

### POST /policy
Retrieves relevant customer support policies.

### POST /agent
Runs the customer support agent.

## Execution
The API is designed to run locally.

Command:

uvicorn app:app --reload

## API Testing
Endpoints should be tested using the locally generated
FastAPI Swagger documentation at /docs.

## Execution Results
Record actual endpoint responses after testing.