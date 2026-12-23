"""
Swiggy Care Copilot - Integrated RAG Service
"""

from src.policy_qa import answer_policy_question
from src.policy_utils import (
    validate_citations,
    format_policy_sources
)


def ask_policy(question: str) -> dict:
    """Return a policy-grounded answer with validated citations."""

    if not isinstance(question, str) or not question.strip():
        return {
            "question": question,
            "answer": "Please enter a valid policy question.",
            "citations": [],
            "citation_validation": {
                "valid": False,
                "valid_citations": [],
                "invalid_citations": []
            },
            "sources": [],
            "status": "invalid_question"
        }

    result = answer_policy_question(question.strip())

    retrieved = result.get("retrieved_policies", [])
    citations = result.get("citations", [])

    source_ids = list(dict.fromkeys(
        str(policy.get("policy_id"))
        for policy in retrieved
        if policy.get("policy_id")
    ))

    # Validate only the IDs returned as citations.
    citation_check = validate_citations(
        " ".join(citations),
        source_ids
    )

    return {
        "question": result.get("question", question),
        "answer": result.get("answer", ""),
        "citations": citations,
        "citation_validation": citation_check,
        "sources": format_policy_sources(retrieved),
        "status": result.get("status", "unknown")
    }


if __name__ == "__main__":
    response = ask_policy(
        "What is the refund policy for a delayed order?"
    )

    print("SWIGGY CARE COPILOT - POLICY RESPONSE")
    print("=" * 50)

    for key, value in response.items():
        print(f"\n{key.upper()}:")
        print(value)