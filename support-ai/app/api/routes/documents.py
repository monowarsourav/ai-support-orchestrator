from __future__ import annotations

from fastapi import APIRouter, File, HTTPException, UploadFile

from ...api.dependencies import get_vector_store
from ...api.schemas import UploadResponse
from ...workflows.ingestion_workflow import IngestionWorkflow

router = APIRouter(prefix="/api", tags=["documents"])


@router.post("/upload", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)) -> UploadResponse:
    raw = await file.read()
    if not raw:
        raise HTTPException(status_code=400, detail="Uploaded file is empty")

    workflow = IngestionWorkflow(get_vector_store())
    try:
        session_id, chunk_count = workflow.ingest(file.filename, raw)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return UploadResponse(session_id=session_id, filename=file.filename, chunks=chunk_count)
