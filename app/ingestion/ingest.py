import os

from app.ingestion.loader import load_document
from app.ingestion.chunker import split_text
from app.embeddings.embedder import generate_embeddings
from app.retrieval.vector_store import VectorStore


def ingest_document(file_path):

    # Step 1: Load document
    text = load_document(file_path)

    if not text.strip():
        raise ValueError("Document is empty")

    # Step 2: Split text into chunks
    chunks = split_text(text)

    # Step 3: Generate embeddings
    embeddings = generate_embeddings(chunks)

    # Step 4: Load existing database
    store = VectorStore()

    if os.path.exists("data/vector_store/index.faiss"):
        store.load()

    # Step 5: Add new document
    store.add(embeddings, chunks)

    # Step 6: Save updated database
    store.save()

    print("Document ingested successfully!")
    print("Total new chunks:", len(chunks))

    return chunks