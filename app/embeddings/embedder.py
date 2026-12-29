
from fastembed import TextEmbedding
import numpy as np

model = None

def get_model():
    global model

    if model is None:
        model = TextEmbedding(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

    return model


def generate_embeddings(chunks):
    embedding_model = get_model()
    embeddings = list(embedding_model.embed(chunks))
    return np.asarray(embeddings, dtype=np.float32)
