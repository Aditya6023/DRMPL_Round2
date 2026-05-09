from pydantic import BaseModel
from typing import List


class StoreRequest(BaseModel):
    text: str


class SearchRequest(BaseModel):
    query: str
    top_k: int = 3


class SearchResult(BaseModel):
    text: str
    score: float