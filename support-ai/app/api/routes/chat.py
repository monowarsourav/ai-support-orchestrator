from __future__ import annotations

from fastapi import APIRouter, File, HTTPException, UploadFile

from ...api.dependencies import get_llm_client, get_retriever, get_vector_store
from ...api.schemas import AnswerResponse, Citation, QuestionRequest, UploadResponse
from ...generation.response_generator import ResponseGenerator
from ...retrieval.context_builder import build_context
from ...workflows.ingestion_workflow import IngestionWorkflow
from ...workflows.rag_workflow import RagWorkflow

router = APIRouter(prefix="/api", tags=["chat"])


@router.post("/chat", response_model=AnswerResponse)
async def chat(payload: QuestionRequest) -> AnswerResponse:
    retriever = get_retriever()
    results = retriever.search(payload.session_id, payload.question, payload.top_k)
    if not results:
        raise HTTPException(status_code=404, detail="No relevant chunks found for this session")
    context = build_context(results)
    answer = await RagWorkflow().answer(payload.question, context)
    citations = [
        Citation(chunk_id=chunk.chunk_id, source=chunk.source, score=score, text=chunk.text)
        for chunk, score in results
    ]
    return AnswerResponse(session_id=payload.session_id, answer=answer, citations=citations)
