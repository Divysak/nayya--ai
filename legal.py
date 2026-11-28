from pydantic import BaseModel, Field

class AskRequest(BaseModel):
    question: str = Field(min_length=5, max_length=5000)

class SearchRequest(BaseModel):
    query: str = Field(min_length=2, max_length=1000)
    limit: int = Field(default=10, ge=1, le=50)

class DecodeRequest(BaseModel):
    text: str = Field(min_length=30, max_length=30000)

class Source(BaseModel):
    document_id: int
    title: str
    citation: str
    excerpt: str
    source_url: str | None = None

class GroundedAnswer(BaseModel):
    answer: str
    sources: list[Source]
    limitations: list[str]
