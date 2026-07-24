from __future__ import annotations

from pydantic import BaseModel, Field


class QuestionRequest(BaseModel):
    document_id: str = Field(..., min_length=1)
    question: str = Field(..., min_length=1)
    top_k: int = Field(default=4, ge=1, le=10)


class UploadResponse(BaseModel):
    document_id: str
    filename: str
    chunks: int


class DeleteResponse(BaseModel):
    document_id: str
    deleted: bool


class Citation(BaseModel):
    chunk_id: str
    source: str
    score: float
    text: str
    metadata: dict[str, str] = Field(default_factory=dict)


class AnswerResponse(BaseModel):
    document_id: str
    answer: str
    citations: list[Citation]
