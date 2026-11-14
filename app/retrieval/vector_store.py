
import faiss
import numpy as np
import os


class VectorStore:

    def __init__(self, dimension=384):
        self.index = faiss.IndexFlatL2(dimension)
        self.chunks = []

    def add(self, embeddings, chunks):
        vectors = np.array(embeddings, dtype="float32")
        self.index.add(vectors)
        self.chunks.extend(chunks)

    def search(self, query_embedding, top_k=3):
        query = np.array(query_embedding, dtype="float32").reshape(1, -1)

        distances, indices = self.index.search(query, top_k)

        results = []

        for i in indices[0]:
            if i != -1:
                results.append(self.chunks[i])

        return results

    def save(self, folder="data/vector_store"):
        os.makedirs(folder, exist_ok=True)

        faiss.write_index(self.index, f"{folder}/index.faiss")
        np.save(f"{folder}/chunks.npy", np.array(self.chunks))

    def load(self, folder="data/vector_store"):
        self.index = faiss.read_index(f"{folder}/index.faiss")
        self.chunks = np.load(
            f"{folder}/chunks.npy",
            allow_pickle=True
        ).tolist()
