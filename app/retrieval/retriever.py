from app.embeddings.embedder import generate_embeddings
from app.retrieval.vector_store import VectorStore


def retrieve_documents(question, top_k=3, max_distance=1.1):

    if not question or not question.strip():
        return []

    store = VectorStore()
    store.load()

    query_embedding = generate_embeddings([question])

    results = store.search(query_embedding, store.index.ntotal)

    unique_chunks = {}

    for result in results:

        text = result["text"]
        distance = result["distance"]

        print("DEBUG QUERY:", question)
        print("DEBUG SOURCE:", result["source"])
        print("DEBUG DISTANCE:", distance)

        if max_distance is not None and distance > max_distance:
            continue

        existing = unique_chunks.get(text)

        if (
            existing is None
            or (
                existing["source"] == "unknown"
                and result["source"] != "unknown"
            )
        ):
            unique_chunks[text] = result

    filtered_results = sorted(
        unique_chunks.values(),
        key=lambda item: item["distance"]
    )

    return filtered_results[:top_k]