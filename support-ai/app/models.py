from pydantic import BaseModel, Field


class UploadResponse(BaseModel):
    session_id: str
    filename: str
    chunks: int


class QuestionRequest(BaseModel):
    session_id: str = Field(..., min_length=1)
    question: str = Field(..., min_length=1)
    top_k: int = Field(default=4, ge=1, le=10)


class Citation(BaseModel):
    chunk_id: str
    source: str
    score: float
    text: str


class AnswerResponse(BaseModel):
    session_id: str
    answer: str
    citations: list[Citation]
