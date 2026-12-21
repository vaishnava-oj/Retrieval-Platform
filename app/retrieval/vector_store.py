
import faiss
import numpy as np
import os


class VectorStore:

    def __init__(self, dimension=384):
        self.dimension = dimension
        self.index = faiss.IndexFlatL2(dimension)
        self.chunks = []

    def add(self, embeddings, chunks):
        vectors = np.asarray(embeddings, dtype="float32")

        if vectors.ndim != 2 or vectors.shape[1] != self.dimension:
            raise ValueError("Invalid embedding dimensions")

        if len(vectors) != len(chunks):
            raise ValueError("Embeddings and chunks count mismatch")

        if not chunks:
            return

        records = []

        for i, chunk in enumerate(chunks):
            if isinstance(chunk, dict):
                record = {
                    "text": chunk["text"],
                    "source": chunk.get("source", "unknown"),
                    "page_number": chunk.get("page_number"),
                    "chunk_id": chunk.get("chunk_id", len(self.chunks) + i)
                }
            else:
                record = {
                    "text": chunk,
                    "source": "unknown",
                    "page_number": None,
                    "chunk_id": len(self.chunks) + i
                }

            records.append(record)

        self.index.add(vectors)
        self.chunks.extend(records)

    def search(self, query_embedding, top_k=3):

        if self.index.ntotal == 0:
            return []

        query = np.asarray(query_embedding, dtype="float32")
        query = query.reshape(1, -1)

        if query.shape[1] != self.dimension:
            raise ValueError("Invalid query embedding dimensions")

        k = min(top_k, self.index.ntotal)

        distances, indices = self.index.search(query, k)

        results = []

        for distance, index in zip(distances[0], indices[0]):

            if index != -1:
                record = self.chunks[index]

                results.append({
                    "text": record["text"],
                    "source": record["source"],
                    "page_number": record["page_number"],
                    "chunk_id": record["chunk_id"],
                    "distance": float(distance)
                })

        return results

    def save(self, folder="data/vector_store"):

        os.makedirs(folder, exist_ok=True)

        faiss.write_index(
            self.index,
            os.path.join(folder, "index.faiss")
        )

        np.save(
            os.path.join(folder, "chunks.npy"),
            np.array(self.chunks, dtype=object)
        )

    def load(self, folder="data/vector_store"):

        index_path = os.path.join(folder, "index.faiss")
        chunks_path = os.path.join(folder, "chunks.npy")

        if not os.path.exists(index_path) or not os.path.exists(chunks_path):
            raise FileNotFoundError("Vector database not found")

        self.index = faiss.read_index(index_path)

        saved_chunks = np.load(
            chunks_path,
            allow_pickle=True
        ).tolist()

        self.chunks = []

        for i, chunk in enumerate(saved_chunks):

            if isinstance(chunk, dict):
                self.chunks.append(chunk)

            else:
                self.chunks.append({
                    "text": chunk,
                    "source": "unknown",
                    "page_number": None,
                    "chunk_id": i
                })

        if self.index.d != self.dimension:
            raise ValueError("Vector database dimension mismatch")

        if self.index.ntotal != len(self.chunks):
            raise ValueError("Vector database and chunks count mismatch")
