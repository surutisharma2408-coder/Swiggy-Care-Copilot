"""
Swiggy Care Copilot - Tool Using AI Agent

Routes customer requests to policy lookup or refund risk tools.
Maintains conversation memory across a session.
"""

from src.memory import ConversationMemory
from src.tools import execute_tool, get_available_tools


class SwiggyCareAgent:

    def __init__(self, session_id="default"):
        self.memory = ConversationMemory(session_id=session_id)
        self.memory.load()

        self.tools = get_available_tools()

    def select_tool(self, message, order_data=None):
        """
        Deterministic intent routing.

        Selects a tool based on the customer's message.
        """

        text = message.lower()

        refund_keywords = [
            "refund risk",
            "refund probability",
            "risk prediction",
            "predict refund",
            "refund chance"
        ]

        if order_data and any(
            keyword in text for keyword in refund_keywords
        ):
            return "refund_risk_prediction"

        policy_keywords = [
            "refund",
            "cancellation",
            "cancel",
            "delivery",
            "delayed",
            "late",
            "policy",
            "compensation",
            "replacement",
            "missing item",
            "damaged",
            "wrong order"
        ]

        if any(keyword in text for keyword in policy_keywords):
            return "policy_lookup"

        if order_data:
            return "refund_risk_prediction"

        return "general_response"

    def process_message(self, message, order_data=None):
        """
        Process customer query and return agent response.
        """

        if not isinstance(message, str) or not message.strip():
            return {
                "success": False,
                "answer": "Please enter a valid message.",
                "tool_used": None
            }

        message = message.strip()

        self.memory.add_message("user", message)

        selected_tool = self.select_tool(
            message,
            order_data
        )

        if selected_tool == "refund_risk_prediction":

            tool_result = execute_tool(
                "refund_risk_prediction",
                order_data
            )

            if tool_result["success"]:
                answer = (
                    "Refund risk analysis completed. "
                    f"Result: {tool_result['result']}"
                )
            else:
                answer = tool_result["error"]

        elif selected_tool == "policy_lookup":

            tool_result = execute_tool(
                "policy_lookup",
                message
            )

            if tool_result["success"]:
                policy_result = tool_result["result"]

                answer = policy_result.get(
                    "answer",
                    "No policy answer was generated."
                )
            else:
                answer = tool_result["error"]

        else:
            tool_result = {
                "success": True,
                "tool": None
            }

            answer = (
                "I can help with refund risk prediction and "
                "Swiggy support policy questions. Please provide "
                "your order details or ask a policy-related question."
            )

        self.memory.add_message("assistant", answer)
        self.memory.save()

        return {
            "success": tool_result.get("success", False),
            "answer": answer,
            "tool_used": selected_tool,
            "tool_result": tool_result,
            "session_id": self.memory.session_id,
            "conversation_history": self.memory.get_recent_context()
        }


if __name__ == "__main__":

    agent = SwiggyCareAgent(session_id="demo_customer")

    response = agent.process_message(
        "What is the refund policy for a delayed order?"
    )

    print("\nSWIGGY CARE COPILOT AGENT")
    print("=" * 45)
    print("\nAnswer:")
    print(response["answer"])
    print("\nTool used:")
    print(response["tool_used"])