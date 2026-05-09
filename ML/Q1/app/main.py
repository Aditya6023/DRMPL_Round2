from fastapi import FastAPI

from schemas import (
    StoreRequest,
    SearchRequest
)

from embedding_service import generate_embedding
from vector_store import store_embedding
from retrieval import retrieve_similar

app = FastAPI(
    title="Mini ML Retrieval System"
)


@app.get("/health")
def health():

    return {
        "status": "running"
    }


@app.post("/store")
def store(request: StoreRequest):

    embedding = generate_embedding(
        request.text
    )

    store_embedding(
        embedding,
        request.text
    )

    return {
        "status": "stored",
        "text": request.text
    }


@app.post("/search")
def search(request: SearchRequest):

    results = retrieve_similar(
        request.query,
        request.top_k
    )

    return {
        "query": request.query,
        "results": results
    }