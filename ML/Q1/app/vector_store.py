import faiss
import numpy as np

DIMENSION = 384

index = faiss.IndexFlatL2(DIMENSION)

documents = []


def store_embedding(embedding, text):

    vector = np.array([embedding]).astype("float32")

    index.add(vector)

    documents.append(text)


def search_embedding(query_embedding, top_k=3):

    vector = np.array([query_embedding]).astype("float32")

    distances, indices = index.search(vector, top_k)

    results = []

    for score, idx in zip(distances[0], indices[0]):

        if idx < len(documents):

            results.append({
                "text": documents[idx],
                "score": float(score)
            })

    return results