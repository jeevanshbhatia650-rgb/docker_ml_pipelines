from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    question: str = Field(..., min_length=2)
    top_k: int = Field(default=3, ge=1, le=10)


class SourceHit(BaseModel):
    doc_id: str
    score: float
    excerpt: str
