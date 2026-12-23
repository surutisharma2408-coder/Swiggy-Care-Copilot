"""
Swiggy Care Copilot - Deterministic Mock LLM

Features:
1. Policy-grounded answer generation
2. Multiple retrieved policy sections
3. Exact policy citations
4. Relevance threshold
5. No-policy fallback
6. Structured response
7. No external API or API key required
"""

import re
from typing import Any


SIMILARITY_THRESHOLD = 0.25


def clean_text(text: str) -> str:
    """Normalize whitespace without changing policy meaning."""
    return re.sub(r"\s+", " ", str(text)).strip()


def validate_policy(policy: dict) -> bool:
    """Check whether a retrieved policy contains usable evidence."""
    return bool(
        policy.get("text")
        and policy.get("policy_id")
    )


def extract_policy_id(text: str) -> str:
    """Extract policy identifiers such as P01 or P12."""
    match = re.search(r"\bP\d{2}\b", text)
    return match.group(0) if match else "POLICY"


def filter_relevant_policies(
    retrieved_policies: list[dict],
    threshold: float = SIMILARITY_THRESHOLD
) -> list[dict]:
    """Keep only policies that pass basic relevance checks."""

    relevant = []

    for policy in retrieved_policies:
        if not validate_policy(policy):
            continue

        score = float(policy.get("score", 0))

        if score >= threshold:
            relevant.append(policy)

    return sorted(
        relevant,
        key=lambda item: float(item.get("score", 0)),
        reverse=True
    )


def build_policy_evidence(
    policies: list[dict]
) -> tuple[str, list[str]]:
    """Build evidence text and unique policy citations."""

    evidence_parts = []
    citations = []

    for policy in policies:
        policy_id = str(policy["policy_id"])
        policy_text = clean_text(policy["text"])

        evidence_parts.append(
            f"[{policy_id}]\n{policy_text}"
        )

        if policy_id not in citations:
            citations.append(policy_id)

    return "\n\n".join(evidence_parts), citations


def generate_answer(
    question: str,
    retrieved_policies: list[dict],
    threshold: float = SIMILARITY_THRESHOLD
) -> dict[str, Any]:
    """
    Generate a deterministic answer using retrieved policy evidence.

    This is a keyless mock LLM, not a generative neural language model.
    """

    question = clean_text(question)

    if not question:
        return {
            "answer": "Please provide a valid customer question.",
            "citations": [],
            "status": "invalid_question",
            "evidence": ""
        }

    relevant_policies = filter_relevant_policies(
        retrieved_policies,
        threshold
    )

    if not relevant_policies:
        return {
            "answer": (
                "I could not find a sufficiently relevant policy "
                "to answer this question. Please contact customer "
                "support for clarification."
            ),
            "citations": [],
            "status": "no_relevant_policy",
            "evidence": ""
        }

    evidence, citations = build_policy_evidence(
        relevant_policies
    )

    answer = (
        "Based on the retrieved Swiggy support policy, "
        "here is the relevant information:\n\n"
        f"{evidence}\n\n"
        "Please note that eligibility and final resolution "
        "depend on the conditions stated in the cited policy."
    )

    return {
        "answer": answer,
        "citations": citations,
        "status": "success",
        "evidence": evidence
    }


def format_response(result: dict[str, Any]) -> str:
    """Format the structured result for display."""

    citation_text = (
        ", ".join(result.get("citations", []))
        if result.get("citations")
        else "No policy citation available"
    )

    return (
        f"Answer:\n{result['answer']}\n\n"
        f"Citations: {citation_text}\n"
        f"Status: {result['status']}"
    )


if __name__ == "__main__":
    sample_policies = [
        {
            "policy_id": "P01",
            "text": "Sample policy text for demonstration.",
            "score": 0.82
        },
        {
            "policy_id": "P02",
            "text": "Another sample policy section.",
            "score": 0.68
        }
    ]

    sample_question = "Can I request a refund?"

    result = generate_answer(
        sample_question,
        sample_policies
    )

    print(format_response(result))