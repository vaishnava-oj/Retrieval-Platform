from app.embeddings.embedder import generate_embeddings
from app.retrieval.vector_store import VectorStore


def retrieve_documents(question, top_k=3):
    store = VectorStore()
    store.load()

    query_embedding = generate_embeddings([question])
    results = store.search(query_embedding, top_k)

    unique_results = list(dict.fromkeys(results))

    return unique_results
