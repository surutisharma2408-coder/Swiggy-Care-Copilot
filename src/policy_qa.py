from src.rag import retrieve_policy
from src.llm import generate_answer


def answer_policy_question(question: str) -> dict:
    if not isinstance(question, str) or not question.strip():
        return {
            "question": question,
            "answer": "Please enter a valid question.",
            "citations": [],
            "status": "invalid_question",
            "retrieved_policies": [],
            "evidence": ""
        }

    retrieved = retrieve_policy(question.strip(), top_k=3)

    result = generate_answer(
        question=question.strip(),
        retrieved_policies=retrieved
    )

    return {
        "question": question.strip(),
        "answer": result["answer"],
        "citations": result["citations"],
        "status": result["status"],
        "retrieved_policies": retrieved,
        "evidence": result.get("evidence", "")
    }