"""Single retrieval tool – student exercise."""


def search_policies(query: str, vector_store, k: int = 4) -> str:
    """Return relevant policy excerpts with their policy IDs."""

    # Retrieve relevant documents from Chroma
    documents = vector_store.similarity_search(query, k=k)

    # Format the retrieved evidence
    evidence = []

    for doc in documents:
        policy_id = doc.metadata["policy_id"]
        content = doc.page_content

        evidence.append(
            f"Source: {policy_id}\nContent:\n{content}"
        )

    # Return all evidence as a single string
    return "\n\n---\n\n".join(evidence)