"""
Swiggy Care Copilot - FastAPI Application

API endpoints:
1. Health check
2. Refund risk prediction
3. Policy question answering
4. AI agent interaction
5. Available tools

Local API only. No paid API keys required.
"""

from typing import Any, Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from src.predict import predict_refund_risk
from src.rag_service import ask_policy
from src.agent import SwiggyCareAgent
from src.tools import get_available_tools


app = FastAPI(
    title="Swiggy Care Copilot API",
    description=(
        "AI-powered customer support API for refund risk "
        "prediction, policy question answering, and agent assistance."
    ),
    version="1.0.0",
    contact={
        "name": "Swiggy Care Copilot Project"
    }
)


# Shared session for the local demonstration API.
agent = SwiggyCareAgent(session_id="api_customer_session")


class RefundRequest(BaseModel):
    order_data: dict[str, Any] = Field(
        ...,
        description="Order features required by the trained refund model."
    )


class PolicyRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        description="Customer question about Swiggy support policies."
    )


class AgentRequest(BaseModel):
    message: str = Field(
        ...,
        min_length=1,
        description="Customer message."
    )
    order_data: Optional[dict[str, Any]] = Field(
        default=None,
        description="Optional order details for refund risk prediction."
    )


@app.get("/", tags=["General"])
def home():
    return {
        "project": "Swiggy Care Copilot",
        "message": "Welcome to Swiggy Care Copilot API",
        "version": "1.0.0",
        "documentation": "/docs",
        "health": "/health"
    }


@app.get("/health", tags=["General"])
def health_check():
    return {
        "status": "healthy",
        "service": "Swiggy Care Copilot API"
    }


@app.get("/tools", tags=["Agent"])
def available_tools():
    return {
        "tools": get_available_tools()
    }


@app.post("/predict/refund", tags=["Refund Prediction"])
def predict_refund(request: RefundRequest):
    """
    Predict refund probability and risk level for an order.
    """

    try:
        result = predict_refund_risk(request.order_data)

        return {
            "success": True,
            "prediction": result
        }

    except FileNotFoundError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=f"Refund prediction failed: {str(error)}"
        )


@app.post("/policy/ask", tags=["Policy RAG"])
def policy_question(request: PolicyRequest):
    """
    Retrieve relevant policy information and answer a question.
    """

    try:
        result = ask_policy(request.question)

        return {
            "success": True,
            "policy_response": result
        }

    except FileNotFoundError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Policy lookup failed: {str(error)}"
        )


@app.post("/agent/chat", tags=["AI Agent"])
def agent_chat(request: AgentRequest):
    """
    Process a customer message through the tool-using agent.
    """

    try:
        result = agent.process_message(
            message=request.message,
            order_data=request.order_data
        )

        return {
            "success": result.get("success", False),
            "agent_response": result
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Agent processing failed: {str(error)}"
        )


@app.get("/about", tags=["General"])
def about():
    return {
        "project": "Swiggy Care Copilot",
        "features": [
            "Refund risk prediction",
            "Policy retrieval augmented generation",
            "Policy citations",
            "Tool-using support agent",
            "Conversation memory",
            "REST API"
        ],
        "technology": [
            "Python",
            "FastAPI",
            "Scikit-learn",
            "Sentence Transformers"
        ]
    }