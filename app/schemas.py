from pydantic import BaseModel
from typing import List, Optional

class QueryRequest(BaseModel):
    query: str

class Source(BaseModel):
    product_id: Optional[str]
    section: Optional[str]
    title: Optional[str]
    score: Optional[float]

class QueryResponse(BaseModel):
    answer: str
    sources: List[Source]
    history: List[str]
