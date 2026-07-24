from __future__ import annotations

from fastapi import APIRouter, File, HTTPException, UploadFile

from ..ai.clients import GrokClient
from .models import AnswerResponse, Citation, QuestionRequest, UploadResponse
from .parsers import extract_text
from .store import InMemoryVectorStore, chunk_text

router = APIRouter(prefix="/api")
store = InMemoryVectorStore()
grok_client = GrokClient()


@router.post("/upload", response_model=UploadResponse)
async def upload_file(file: UploadFile = File(...)) -> UploadResponse:
    raw = await file.read()
    if not raw:
        raise HTTPException(status_code=400, detail="Uploaded file is empty")

    try:
        text = extract_text(file.filename, raw)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    chunks = chunk_text(text)
    if not chunks:
        raise HTTPException(status_code=400, detail="No extractable text found in file")

    session = store.create_session(file.filename, chunks)
    return UploadResponse(session_id=session.session_id, filename=session.filename, chunks=len(session.chunks))


@router.post("/qa", response_model=AnswerResponse)
async def qa(payload: QuestionRequest) -> AnswerResponse:
    session = store.get_session(payload.session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    matches = store.search(payload.session_id, payload.question, payload.top_k)
    if not matches:
        raise HTTPException(status_code=404, detail="No relevant chunks found for this session")

    context = "\n\n".join(chunk.text for chunk, _ in matches)
    answer = await grok_client.answer(payload.question, context)
    citations = [
        Citation(chunk_id=chunk.chunk_id, source=chunk.source, score=score, text=chunk.text)
        for chunk, score in matches
    ]
    return AnswerResponse(session_id=payload.session_id, answer=answer, citations=citations)
