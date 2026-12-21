
import os

from app.ingestion.loader import load_document
from app.ingestion.chunker import split_text
from app.embeddings.embedder import generate_embeddings
from app.retrieval.vector_store import VectorStore


def ingest_document(file_path):

    # Step 1: Load document with metadata
    documents = load_document(file_path)

    if not documents or not any(
        document["text"].strip() for document in documents
    ):
        raise ValueError("Document is empty")

    # Step 2: Split documents into metadata-rich chunks
    chunks = split_text(documents)

    if not chunks:
        raise ValueError("No valid text chunks found")

    # Step 3: Generate embeddings from chunk text
    texts = [chunk["text"] for chunk in chunks]
    embeddings = generate_embeddings(texts)

    # Step 4: Load existing database if available
    store = VectorStore()

    if os.path.exists("data/vector_store/index.faiss"):
        store.load()

    # Step 5: Add chunks with metadata
    store.add(embeddings, chunks)

    # Step 6: Save updated database
    store.save()

    print("Document ingested successfully!")
    print("Total new chunks:", len(chunks))

    return chunks
