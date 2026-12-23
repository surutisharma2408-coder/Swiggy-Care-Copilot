# AI Agent Report

## Objective
Build an AI-powered customer support assistant.

## Agent Components
- Ticket classification
- Refund risk prediction
- Policy retrieval
- Mock LLM response generation
- Conversation memory

## Workflow
1. Receive customer query.
2. Classify the ticket.
3. Retrieve relevant policies.
4. Generate a policy-grounded response.
5. Store conversation history.
6. Return the response.

## Tools
- policy_search_tool
- refund_risk_tool
- ticket_classification_tool

## Memory
ConversationMemory stores messages by session ID.

## Safety
Unresolved cases should be referred to human support.

## Limitations
The current agent uses deterministic routing and a mock LLM.