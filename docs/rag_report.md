# Part D: Policy Retrieval-Augmented Generation System

## 1. Objective
Build a policy-based question-answering system for Swiggy
customer support using Retrieval-Augmented Generation.

## 2. Policy Data Source
- Input: data/raw/policies.md
- Policy identifiers: P01-P12
- Source content is generated synthetically.

## 3. Document Processing
The policy document is divided into sections.
Each section is associated with its policy identifier.

## 4. Embedding Model
- Model: sentence-transformers/all-MiniLM-L6-v2
- Framework: Sentence Transformers
- Embeddings are cached locally after initial download.

## 5. Retrieval Method
- Customer questions are converted into embeddings.
- Policy sections are converted into embeddings.
- Cosine similarity ranks relevant policy sections.
- Top three matching sections are retrieved.

## 6. Answer Generation
A deterministic, keyless mock LLM generates responses
using retrieved policy evidence.

No paid API or external LLM API key is required.

## 7. Citation Handling
The system returns policy identifiers with answers.
Citation validation checks whether cited policy IDs
exist among retrieved source policies.

## 8. Fallback Handling
When no policy passes the relevance threshold,
the system returns a clarification message instead
of inventing a policy answer.

## 9. Main Components
- src/rag.py
- src/llm.py
- src/policy_qa.py
- src/policy_utils.py
- src/rag_service.py

## 10. Limitations
The answer generator is deterministic and does not
perform free-form language generation.
Retrieval quality depends on policy chunking,
embedding similarity, and the selected threshold.

## 11. Verification Status
Implementation prepared.
Runtime and retrieval evaluation are pending.