from __future__ import annotations

from fastapi import APIRouter, File, HTTPException, UploadFile

from ...api.dependencies import get_vector_store
from ...api.schemas import DeleteResponse, UploadResponse
from ...workflows.ingestion_workflow import IngestionWorkflow

router = APIRouter(prefix='/api/kb', tags=['kb'])


@router.post('/upload', response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)) -> UploadResponse:
    raw = await file.read()
    if not raw:
        raise HTTPException(status_code=400, detail='Uploaded file is empty')

    workflow = IngestionWorkflow(get_vector_store())
    try:
        document_id, chunk_count = workflow.ingest(file.filename or 'unknown', raw, file.content_type)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return UploadResponse(document_id=document_id, filename=file.filename or 'unknown', chunks=chunk_count)


@router.delete('/{document_id}', response_model=DeleteResponse)
async def delete_document(document_id: str) -> DeleteResponse:
    deleted = get_vector_store().delete_document(document_id)
    if not deleted:
        raise HTTPException(status_code=404, detail='Knowledge base document not found')
    return DeleteResponse(document_id=document_id, deleted=True)
