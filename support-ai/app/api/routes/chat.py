from __future__ import annotations

from fastapi import APIRouter, HTTPException

from ...api.dependencies import get_retriever
from ...api.schemas import AnswerResponse, Citation, QuestionRequest
from ...generation.response_generator import ResponseGenerator
from ...retrieval.context_builder import build_context
from ...workflows.rag_workflow import RagWorkflow

router = APIRouter(prefix='/api', tags=['chat'])


@router.post('/qa', response_model=AnswerResponse)
async def chat(payload: QuestionRequest) -> AnswerResponse:
    retriever = get_retriever()
    results = retriever.search(payload.document_id, payload.question, payload.top_k)
    if not results:
        raise HTTPException(status_code=404, detail='No relevant chunks found for this document')
    context = build_context(results)
    answer = await RagWorkflow(ResponseGenerator()).answer(payload.question, context)
    citations = [
        Citation(
            chunk_id=hit.chunk.chunk_id,
            source=hit.chunk.source,
            score=hit.score,
            text=hit.chunk.text,
            metadata=hit.chunk.metadata,
        )
        for hit in results
    ]
    return AnswerResponse(document_id=payload.document_id, answer=answer, citations=citations)
