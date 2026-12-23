"""
Swiggy Care Copilot - Agent Tools

Available tools:
1. Refund risk prediction
2. Policy lookup
3. Customer order information validation
"""

from typing import Any

from src.predict import predict_refund_risk
from src.rag_service import ask_policy


def refund_risk_tool(order_data: dict) -> dict:
    """
    Predict refund probability for an order.

    Input:
        order_data: Dictionary containing order features.

    Output:
        Refund probability and risk level.
    """

    if not isinstance(order_data, dict) or not order_data:
        return {
            "success": False,
            "error": "Valid order data is required."
        }

    try:
        result = predict_refund_risk(order_data)

        return {
            "success": True,
            "tool": "refund_risk_prediction",
            "result": result
        }

    except FileNotFoundError:
        return {
            "success": False,
            "error": "Refund prediction model is not available. Train the model first."
        }

    except Exception as error:
        return {
            "success": False,
            "error": f"Refund prediction failed: {str(error)}"
        }


def policy_lookup_tool(question: str) -> dict:
    """
    Retrieve relevant policy information for a customer question.
    """

    if not isinstance(question, str) or not question.strip():
        return {
            "success": False,
            "error": "A valid policy question is required."
        }

    try:
        result = ask_policy(question.strip())

        return {
            "success": True,
            "tool": "policy_lookup",
            "result": result
        }

    except Exception as error:
        return {
            "success": False,
            "error": f"Policy lookup failed: {str(error)}"
        }


def get_available_tools() -> list:
    """Return descriptions of tools available to the agent."""

    return [
        {
            "name": "refund_risk_prediction",
            "description": (
                "Predict the probability and risk level of a refund "
                "using order information."
            ),
            "input": "order_data dictionary"
        },
        {
            "name": "policy_lookup",
            "description": (
                "Retrieve relevant Swiggy policies and policy citations "
                "for a customer question."
            ),
            "input": "customer question string"
        }
    ]


def execute_tool(
    tool_name: str,
    tool_input: Any
) -> dict:
    """
    Execute a tool selected by the agent.
    """

    if tool_name == "refund_risk_prediction":
        return refund_risk_tool(tool_input)

    if tool_name == "policy_lookup":
        return policy_lookup_tool(tool_input)

    return {
        "success": False,
        "error": f"Unknown tool: {tool_name}"
    }


if __name__ == "__main__":

    print("AVAILABLE SWIGGY CARE COPILOT TOOLS")
    print("=" * 45)

    for tool in get_available_tools():
        print(f"\nTool: {tool['name']}")
        print(f"Description: {tool['description']}")
        print(f"Input: {tool['input']}")





