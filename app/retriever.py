from app.embeddings.embedder import generate_embeddings
from app.retrieval.vector_store import VectorStore


def retrieve_documents(question, top_k=3):

    # Load saved FAISS database
    store = VectorStore()
    store.load()

    # Convert question into embedding
    query_embedding = generate_embeddings([question])

    # Search for relevant chunks
    results = store.search(query_embedding, top_k)

    return results