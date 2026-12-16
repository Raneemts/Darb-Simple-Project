# Darb-Simple-Project
# Darb — Multi-Agent Policy Assistant

**Final Project | Advanced Agentic AI Systems Engineering**

## 1. Project Overview

Darb is a multi-agent customer-support assistant designed to
answer transport policy questions using Retrieval-Augmented
Generation (RAG).

The system retrieves relevant information from fictional
transport policy documents, generates answers with citations,
and reviews responses to ensure accuracy and reduce hallucinations.

The assistant supports both English and Arabic questions.

## 2. Problem Definition

Customers may face difficulties finding accurate information
about transport fares, refunds, delays, and cancellations.

Manually searching through multiple policy documents can be
time-consuming and may lead to misunderstanding policy rules.

Darb addresses this problem by providing automated,
evidence-based answers through a multi-agent AI system.

### Target Users

- Public transport customers.
- Customer-support employees.
- Users seeking information about transport policies.

### Why AI Agents?

AI agents divide the problem into specialized tasks, including
classification, information retrieval, answer generation,
and verification. This improves modularity, reliability,
and maintainability.

## 3. Agent Architecture

The system consists of four specialized agents and one
Python-based orchestrator.

| Component | Responsibility | Output |
|---|---|---|
| Classification Agent | Determines whether the question is related to transport policies | RELEVANT or IRRELEVANT |
| Research Agent | Retrieves relevant policy passages using RAG | Evidence with policy IDs |
| Answer Agent | Generates an answer using only retrieved evidence | Draft answer with citations |
| Review Agent | Reviews and corrects unsupported claims | Final answer with citations |
| Policy Manager | Initializes and coordinates the agents | Complete execution results |

The Policy Manager is an orchestrator, not an AI agent.

The Classification, Answer, and Review agents share the
same LLM. The Research Agent uses the RAG retrieval tool.

## 4. System Workflow

```mermaid
flowchart TD
    A[User Question] --> B[Classification Agent]
    B --> C{Relevant Question?}
    C -->|Yes| D[Research Agent]
    C -->|No| H[Out-of-Scope Response]
    D --> E[Answer Agent]
    E --> F[Review Agent]
    F --> G[Final Answer with Citations]
    I[(Chroma Vector Store)] --> D
```

### Workflow Steps

1. The user submits a question.
2. The Classification Agent determines its relevance.
3. If the question is irrelevant, the system returns an
   out-of-scope response.
4. If the question is relevant, the Research Agent retrieves
   policy evidence from Chroma.
5. The Answer Agent generates a draft using the evidence.
6. The Review Agent checks the draft for accuracy,
   unsupported claims, and correct citations.
7. The Policy Manager returns the final answer.

## 5. Reasoning Pattern

### Reflection and Self-Critique

The system implements the Reflection and Self-Critique
reasoning pattern through the Review Agent.

The Review Agent evaluates the draft answer by:

- Checking factual accuracy against retrieved evidence.
- Identifying unsupported claims.
- Correcting inaccurate information.
- Verifying policy citations.
- Ensuring the system abstains when evidence is insufficient.

This improves answer reliability and helps reduce hallucinations.

## 6. Conditional Routing

The Classification Agent introduces a decision point
into the workflow.

- RELEVANT: Continue to the Research, Answer, and Review agents.
- IRRELEVANT: Return an out-of-scope response.

This prevents unnecessary retrieval and LLM calls for
unrelated questions.

A relevant question may still have insufficient evidence.
In this case, the system retrieves the available evidence
and abstains from providing unsupported information.

## 7. Tool Integration

The system uses a single RAG tool called `search_policies`,
implemented in `tools.py`.

The tool:

1. Receives the user's question.
2. Performs similarity search using the Chroma vector store.
3. Retrieves relevant policy passages.
4. Returns the passages with their policy IDs.

Example citation format:

[TRAIN-01]

The retrieved evidence is passed to both the Answer Agent
and the Review Agent.

## 8. Technologies Used

- Python
- Google Colab
- LangChain
- Groq LLM
- Chroma Vector Store
- Retrieval-Augmented Generation (RAG)
- Text Embeddings
- Markdown

## 9. Project Structure

```text
Darb_Policy_Assistant/
│
├── Darb_Policy_Assistant_Completed.ipynb
├── tools.py
├── README.md
│
└── data/
    └── policies/
        └── Synthetic policy documents
```

## 10. Setup Instructions

1. Download and extract the project ZIP.
2. Open the completed notebook in Google Colab.
3. Open the Secrets section in Google Colab.
4. Add a secret named `GROQ_API_KEY`.
5. Enable notebook access for the secret.
6. Run the setup cells to install the required dependencies.
7. Upload the original project ZIP when requested.
8. Run the remaining notebook cells in order.
9. Review the generated test results.

Do not include API keys directly in the source code.

## 11. Testing

The system is tested using questions covering fares,
refunds, cancellations, insufficient evidence, Arabic
language support, and irrelevant topics.

| Test | Question | Expected Behavior | Actual Result |
|---|---|---|---|
| 1 | What is the metro fare? | Return fare information with citations if supported | Pending |
| 2 | Can I get a refund if my trip is delayed? | Explain refund conditions using evidence | Pending |
| 3 | What is the cancellation policy? | Return supported cancellation rules with citations | Pending |
| 4 | Does Darb provide free international flights? | Abstain if the information is unsupported | Pending |
| 5 | كم سعر تذكرة المترو؟ | Return an Arabic answer with citations if supported | Pending |
| 6 | What is the capital of France? | Classify as irrelevant and skip retrieval | Pending |

### Evaluation Criteria

- Factual accuracy.
- Correct policy citations.
- Relevance classification.
- Abstention when evidence is insufficient.
- Arabic and English language support.
- Correct execution of the agent workflow.
- Correct conditional routing.

## 12. Draft and Final Answer Comparison

The draft and final answers are compared to evaluate
the effectiveness of the Review Agent.

### Test 1: Metro Fare

**Question:** What is the metro fare?

**Draft Answer:**

To be recorded after execution.

**Final Answer:**

To be recorded after execution.

**Observation:**

Check whether the reviewer corrected any inaccurate
information, unsupported claims, or missing citations.

### Test 2: Delay Refund

**Question:** Can I get a refund if my trip is delayed?

**Draft Answer:**

To be recorded after execution.

**Final Answer:**

To be recorded after execution.

**Observation:**

Check whether the reviewer verified refund eligibility,
conditions, and policy citations.

The reviewer may retain the original answer if it is
already accurate and fully supported by the evidence.

## 13. Safety and Reliability

The system follows these constraints:

- Uses only the supplied policy documents as factual sources.
- Does not invent policy rules.
- Includes policy IDs when making supported policy claims.
- Abstains when evidence is insufficient.
- Rejects unrelated questions.
- Does not access real customer information.
- Does not execute refunds or financial transactions.
- Does not expose API keys.

All policy documents are synthetic training documents
and are not official Darb or SDAIA policies.

## 14. Limitations

- Answer quality depends on the retrieved policy evidence.
- The system may retrieve irrelevant policy passages.
- The Classification Agent may incorrectly classify
  ambiguous questions.
- The Review Agent cannot guarantee complete factual accuracy.
- Arabic retrieval quality depends on the embedding model.
- The system requires internet access and a valid Groq API key.
- The system does not support real-time transport information
  or actual customer transactions.

## 15. Future Improvements

- Add conversation memory for follow-up questions.
- Improve multilingual retrieval.
- Add a confidence assessment mechanism.
- Introduce a retry mechanism when evidence is insufficient.
- Develop a simple customer-support interface.
- Expand the policy knowledge base.

## 16. Conclusion

Darb demonstrates how a multi-agent AI system can combine
question classification, RAG retrieval, answer generation,
and reflection to provide evidence-based customer support.

The system uses specialized agents, sequential orchestration,
conditional routing, and policy citations to improve the
reliability and efficiency of generated answers.

The additional Classification Agent enhances the original
three-agent architecture by filtering unrelated questions
before retrieval and answer generation.
