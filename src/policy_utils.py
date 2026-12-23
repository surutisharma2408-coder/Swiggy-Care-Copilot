"""
Policy utilities for Swiggy Care Copilot.
Provides policy ID extraction, citation validation,
and safe formatting of retrieved policy evidence.
"""

import re
from typing import Any


POLICY_ID_PATTERN = re.compile(r"\bP\d{2}\b")


def extract_policy_ids(text: str) -> list[str]:
    """Extract unique policy IDs from text."""
    return list(dict.fromkeys(POLICY_ID_PATTERN.findall(text)))


def validate_citations(
    answer: str,
    source_policy_ids: list[str]
) -> dict[str, Any]:
    """Check that citations in an answer exist in source policies."""

    cited_ids = extract_policy_ids(answer)
    valid_ids = set(source_policy_ids)

    valid_citations = [
        policy_id for policy_id in cited_ids
        if policy_id in valid_ids
    ]

    invalid_citations = [
        policy_id for policy_id in cited_ids
        if policy_id not in valid_ids
    ]

    return {
        "valid": len(invalid_citations) == 0,
        "valid_citations": valid_citations,
        "invalid_citations": invalid_citations
    }


def format_policy_sources(
    retrieved_policies: list[dict]
) -> list[dict]:
    """Return clean source metadata for API and agent use."""

    sources = []

    for policy in retrieved_policies:
        policy_id = policy.get("policy_id", "POLICY")

        sources.append({
            "policy_id": policy_id,
            "relevance_score": round(
                float(policy.get("score", 0)), 4
            ),
            "source": "data/raw/policies.md"
        })

    return sources