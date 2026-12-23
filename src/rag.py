from pathlib import Path
import re

import numpy as np
from sentence_transformers import SentenceTransformer

ROOT = Path(__file__).resolve().parent.parent
POLICY_PATH = ROOT / "data" / "raw" / "policies.md"

# Required assignment embedding model
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

_model = None
_policy_chunks = None
_policy_embeddings = None


def load_embedding_model():
    global _model

    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)

    return _model


def load_policy_chunks():
    if not POLICY_PATH.exists():
        raise FileNotFoundError(
            f"Policy file not found: {POLICY_PATH}"
        )

    text = POLICY_PATH.read_text(encoding="utf-8")

    # Split policy file into sections while keeping each section's text.
    sections = re.split(r"(?m)(?=^#{1,3}\s+)", text)

    chunks = []

    for section in sections:
        section = section.strip()

        if not section:
            continue

        policy_ids = re.findall(r"\bP\d{2}\b", section)
        policy_id = policy_ids[0] if policy_ids else "POLICY"

        chunks.append({
            "policy_id": policy_id,
            "text": section
        })

    # Fallback for a file without Markdown headings.
    if not chunks:
        chunks = [{
            "policy_id": "POLICY",
            "text": text.strip()
        }]

    return chunks


def build_policy_index():
    global _policy_chunks, _policy_embeddings

    if _policy_chunks is not None and _policy_embeddings is not None:
        return

    _policy_chunks = load_policy_chunks()

    model = load_embedding_model()

    texts = [chunk["text"] for chunk in _policy_chunks]

    _policy_embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )


def retrieve_policy(question, top_k=3):
    build_policy_index()

    model = load_embedding_model()

    question_embedding = model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )[0]

    scores = np.dot(_policy_embeddings, question_embedding)

    best_indices = np.argsort(scores)[::-1][:top_k]

    results = []

    for index in best_indices:
        results.append({
            "policy_id": _policy_chunks[index]["policy_id"],
            "text": _policy_chunks[index]["text"],
            "score": float(scores[index])
        })

    return results


if __name__ == "__main__":
    question = "When can a customer get a refund?"
    results = retrieve_policy(question)

    for item in results:
        print(f"\nPolicy: {item['policy_id']}")
        print(f"Similarity: {item['score']:.4f}")
        print(item["text"])