from embedding_service import generate_embedding
from vector_store import search_embedding


def retrieve_similar(query, top_k=3):

    query_embedding = generate_embedding(query)

    results = search_embedding(
        query_embedding,
        top_k
    )

    return results