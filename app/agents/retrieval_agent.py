
from app.retrieval.retriever import retrieve_documents


def retrieval_agent(question, top_k=3, max_distance=1.1):

    results = retrieve_documents(
        question,
        top_k=top_k,
        max_distance=max_distance
    )

    return results
