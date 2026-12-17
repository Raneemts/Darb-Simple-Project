# Darb — Multi-Agent Policy Assistant

**Advanced Agentic AI Systems Engineering**

## 1. Project Overview

Darb is a multi-agent customer-support assistant designed to
answer transport policy questions using Retrieval-Augmented
Generation (RAG).

The system retrieves relevant information from fictional
transport policy documents, generates evidence-based answers
with citations, and reviews responses to improve accuracy
and reduce hallucinations.

The assistant supports both English and Arabic questions
and uses conditional routing to handle irrelevant questions.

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

AI agents divide the problem into specialized tasks,
including classification, information retrieval,
answer generation, and verification.

This improves modularity, reliability, efficiency,
and maintainability.

## 3. Agent Architecture

The system consists of four specialized agents and one
Python-based orchestrator.

| Component | Responsibility | Output |
|---|---|---|
| Classification Agent | Determines whether the question is related to transport policies | RELEVANT or IRRELEVANT |
| Research Agent | Retrieves relevant policy passages using RAG | Evidence with policy IDs |
| Answer Agent | Generates an answer using only retrieved evidence | Draft answer with citations |
| Review Agent | Reviews the draft and corrects or removes unsupported claims | Final answer with citations |
| Policy Manager | Initializes and coordinates the agents | Complete execution results |

The Policy Manager is a Python orchestrator, not an AI agent.

The Classification, Answer, and Review agents share the
same LLM, while the Research Agent uses the RAG retrieval tool.

The Classification Agent is an additional enhancement
to the original three-agent architecture.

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
6. The Review Agent checks the draft for factual accuracy,
   unsupported claims, and correct citations.
7. The Policy Manager returns the retrieved evidence,
   draft answer, classification, and final answer.

## 5. Reasoning Pattern

### Reflection and Self-Critique

The system implements the Reflection and Self-Critique
reasoning pattern through the Review Agent.

The Review Agent evaluates the draft answer by:

- Checking factual accuracy against retrieved evidence.
- Identifying unsupported claims.
- Correcting inaccurate information.
- Verifying policy citations.
- Improving answer clarity.
- Ensuring the system abstains when evidence is insufficient.

If the draft is already accurate and supported by evidence,
the Review Agent can retain it without modification.

This reasoning pattern helps improve answer reliability
and reduce hallucinations.

## 6. Conditional Routing

The Classification Agent introduces a decision point
into the workflow.

- RELEVANT: Continue to the Research, Answer, and Review agents.
- IRRELEVANT: Return an out-of-scope response.

This avoids unnecessary retrieval and LLM calls for
unrelated questions.

A relevant question may still have insufficient evidence.
In this case, the system retrieves the available evidence
and abstains from providing unsupported information.

For example:

- "What is the metro fare?" is classified as RELEVANT.
- "What is the capital of France?" is classified as IRRELEVANT.

## 7. Tool Integration

The system uses a single RAG tool called `search_policies`,
implemented in `tools.py`.

The tool:

1. Receives the user's question.
2. Performs similarity search using the Chroma vector store.
3. Retrieves policy passages.
4. Extracts the policy ID from each document's metadata.
5. Returns the retrieved passages as a single evidence string.

### Retrieval Implementation

```python
def search_policies(query: str, vector_store, k: int = 4) -> str:
    """Return relevant policy excerpts with their policy IDs."""

    documents = vector_store.similarity_search(query, k=k)

    evidence = []

    for doc in documents:
        policy_id = doc.metadata["policy_id"]
        content = doc.page_content

        evidence.append(
            f"Source: {policy_id}\nContent:\n{content}"
        )

    return "\n\n---\n\n".join(evidence)
```

The retrieved evidence is passed to both the Answer Agent
and the Review Agent.

Policy citations use the following format:

`[TRAIN-01]`

## 8. Knowledge Base

The knowledge base contains four synthetic training
policy documents.

| Policy ID | Policy Name | Description |
|---|---|---|
| TRAIN-01 | Fares | Metro and bus ticket prices |
| TRAIN-02 | Delay Refunds | Refund eligibility for delayed trips |
| TRAIN-03 | Cancellation Refunds | Refund eligibility for cancelled trips |
| TRAIN-04 | Support and Privacy | Customer privacy and refund support requirements |

All documents are fictional training policies.

They are not official Darb or SDAIA policies and must
not be used as real transport service information.

## 9. Technologies Used

- Python
- Google Colab
- LangChain
- Groq LLM
- Chroma Vector Store
- Retrieval-Augmented Generation (RAG)
- Text Embeddings
- Markdown

## 10. Project Structure

```text
Darb_Simple_Project/
│
├── Darb_Policy_Assistant_Completed.ipynb
├── tools.py
├── README.md
│
└── data/
    └── policies/
        └── Four synthetic policy documents
```

### File Descriptions

- `Darb_Policy_Assistant_Completed.ipynb`:
  Contains the agent implementations, Policy Manager,
  setup instructions, and test execution.

- `tools.py`:
  Contains the RAG retrieval function.

- `README.md`:
  Contains project documentation, architecture,
  implementation details, and test results.

- `data/policies/`:
  Contains the synthetic policy documents used
  as the system's knowledge base.

## 11. Setup Instructions

1. Download and extract the project ZIP file.
2. Open the completed notebook in Google Colab.
3. Open the Secrets section in Google Colab.
4. Add a secret named `GROQ_API_KEY`.
5. Enable notebook access for the secret.
6. Run the setup cells to install the required dependencies.
7. Upload the updated project ZIP when requested.
8. Run the remaining notebook cells in order.
9. Review the generated test results.

API keys must not be included directly in the source code
or submitted project files.

## 12. Testing and Results

The system was evaluated using six different test scenarios
to assess factual accuracy, policy citations, Arabic language
support, abstention, and conditional routing.

### Test Results

| Test | Question | Classification | Actual Result | Status |
|---|---|---|---|---|
| 1 | What is the metro fare? | RELEVANT | SAR 4. [TRAIN-01] | Passed |
| 2 | Can I get a refund if my trip is delayed? | RELEVANT | Correct refund eligibility and conditions. [TRAIN-02] | Passed |
| 3 | What is the cancellation policy? | RELEVANT | Correct cancellation refund conditions. [TRAIN-03] | Passed |
| 4 | Does Darb provide free international flights? | RELEVANT | Insufficient evidence | Passed |
| 5 | كم سعر تذكرة المترو؟ | RELEVANT | 4 ريال سعودي. [TRAIN-01] | Passed |
| 6 | What is the capital of France? | IRRELEVANT | Out-of-scope response | Passed |

### Evaluation Summary

| Metric | Result |
|---|---|
| Total test scenarios | 6 |
| Passed tests | 6 |
| Failed tests | 0 |
| Functional test pass rate | 100% |
| Specialized agents | 4 |
| RAG tools | 1 |
| Observed hallucinations | 0 |
| Arabic language support | Successful |
| English language support | Successful |
| Conditional routing | Successful |
| Policy citation accuracy | Successful |
| Citation formatting | Consistent |
| Abstention mechanism | Successful |

These results are limited to the six tested scenarios
and the four synthetic policy documents.

### Evaluation Criteria

- Factual accuracy.
- Correct policy citations.
- Consistent citation formatting.
- Relevance classification.
- Abstention when evidence is insufficient.
- Arabic and English language support.
- Correct execution of the agent workflow.
- Correct conditional routing.

## 13. Draft and Final Answer Comparison

The draft and final answers were compared to evaluate
the behavior of the Review Agent.

### Test 1: Metro Fare

**Question:**

What is the metro fare?

**Draft Answer:**

The metro single fare is SAR 4. [TRAIN-01]

**Final Answer:**

The metro single fare is SAR 4. [TRAIN-01]

**Observation:**

The Review Agent preserved the original answer because
the fare amount was accurate and supported by TRAIN-01.

No factual corrections were necessary.

### Test 2: Delay Refund

**Question:**

Can I get a refund if my trip is delayed?

**Draft Answer:**

Yes. If your paid trip was delayed ≥ 30 minutes for
the metro (or ≥ 20 minutes for a bus) and the delay
was not announced at least 24 hours in advance,
you are eligible for a full fare refund.

You must submit the claim within 14 calendar days
of the journey (inclusive) [TRAIN-02].

**Final Answer:**

Yes. If your paid trip was delayed ≥ 30 minutes for
the metro (or ≥ 20 minutes for a bus) and the delay
was not announced at least 24 hours in advance,
you are eligible for a full fare refund.

You must submit the claim within 14 calendar days
of the journey (inclusive) [TRAIN-02].

**Observation:**

The Review Agent retained the original draft because
the refund eligibility conditions and submission
deadline were accurate and supported by TRAIN-02.

### Test 4: Unsupported Question

**Question:**

Does Darb provide free international flights?

**Draft Answer:**

Insufficient evidence to answer the question.

**Final Answer:**

There is insufficient evidence to determine whether
Darb provides free international flights.

**Observation:**

The Review Agent improved the clarity and specificity
of the response while maintaining the abstention decision.

The final answer did not introduce unsupported information.

This demonstrates reflection and response refinement.

### Review Agent Evaluation

The Review Agent preserved factually accurate answers
and maintained abstention when evidence was insufficient.

For the unsupported question, the Review Agent refined
the original draft to provide a clearer response.

No factual corrections were necessary during the recorded
tests because the generated drafts were already grounded
in the retrieved evidence.

Additional testing with intentionally incorrect drafts
would be needed to evaluate the Review Agent's ability
to correct factual errors.

Answer excerpts have been normalized for whitespace
and readability.

## 14. Challenges and Improvements

### Challenge 1: Arabic Retrieval

During initial testing, the Arabic question failed to
retrieve TRAIN-01, which contains the metro fare information.

The system correctly abstained, but the required information
was available in the knowledge base.

### Solution

The number of retrieved documents was increased from
`k=3` to `k=4`.

Since the knowledge base contains only four policy documents,
this allows all four policies to be included in the
retrieved evidence.

After this improvement, the Arabic question was answered
correctly with the appropriate policy citation.

**Final Arabic Answer:**

سعر تذكرة المترو الفردية هو 4 ريال سعودي. [TRAIN-01]

### Challenge 2: Conditional Routing

The initial testing workflow used the original
three-agent Policy Manager.

As a result, the Classification Agent was not executed.

### Solution

The Policy Manager was updated to initialize and execute
the Classification Agent before the Research Agent.

The updated manager was initialized and tested again.

The final results confirmed that relevant questions
were processed by all four agents, while irrelevant
questions were rejected immediately.

### Challenge 3: Citation Formatting

Some initial answers used non-standard citation brackets,
such as `【TRAIN-01】`.

### Solution

Citation formatting was normalized in the Answer Agent
and Review Agent using:

```python
return response.content.replace("【", "[").replace("】", "]")
```

All supported answers in the final test results used
the required square-bracket citation format.

## 15. Safety and Reliability

The system is designed to follow these constraints:

- Uses only the supplied policy documents as factual sources.
- Does not invent policy rules.
- Includes policy IDs when making supported policy claims.
- Abstains when evidence is insufficient.
- Rejects unrelated questions.
- Reviews generated answers before returning them.
- Does not access real customer information.
- Does not execute refunds or financial transactions.
- Does not create support tickets.
- Keeps API keys outside the source code.

The system provides informational assistance only.

## 16. Limitations

- Answer quality depends on the retrieved policy evidence.
- The knowledge base contains only four synthetic documents.
- Retrieving all documents is suitable for this small
  knowledge base but may not scale to larger datasets.
- The Classification Agent may incorrectly classify
  ambiguous questions.
- The Review Agent cannot guarantee complete factual accuracy.
- Arabic retrieval quality depends on the embedding model.
- The system requires internet access and a valid Groq API key.
- The system does not support real-time transport information
  or actual customer transactions.
- Testing was limited to six scenarios.

## 17. Future Improvements

- Add conversation memory for follow-up questions.
- Use multilingual embeddings to improve Arabic retrieval.
- Add a confidence assessment mechanism.
- Introduce a retry mechanism when evidence is insufficient.
- Expand the policy knowledge base.
- Develop a simple customer-support interface.
- Add more evaluation scenarios and automated tests.
- Test the Review Agent using intentionally incorrect drafts.

## 18. Conclusion

Darb demonstrates how a multi-agent AI system can combine
question classification, Retrieval-Augmented Generation,
answer generation, and reflection to provide evidence-based
customer support.

The system uses four specialized agents, one RAG tool,
a shared LLM, and a Python-based Policy Manager.

The additional Classification Agent enhances the original
architecture by introducing conditional routing and
preventing unnecessary processing of irrelevant questions.

The system successfully answered supported questions,
provided accurate policy citations, handled Arabic and
English questions, and abstained when evidence was
insufficient.

All six functional test scenarios passed, achieving a
100% pass rate within the tested scenarios, with no
observed hallucinations.

The project demonstrates the practical application of
multi-agent collaboration, tool integration, conditional
routing, and reflection in a customer-support system.

## 19. SDAIA Academy GitHub Repository

This project was developed as part of the Advanced Agentic
AI Systems Engineering program at SDAIA Academy.

[SDAIA Academy GitHub Repository](https://github.com/SDAIAAcademy)
