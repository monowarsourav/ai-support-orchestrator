from __future__ import annotations

from uuid import uuid4

from ..ingestion.chunkers.recursive_chunker import recursive_chunk
from ..ingestion.metadata import build_metadata
from ..ingestion.parsers.text_parser import extract_text
from ..models import Chunk
from ..storage.vector_store import QdrantVectorStore


class IngestionWorkflow:
    def __init__(self, store: QdrantVectorStore) -> None:
        self.store = store

    def ingest(self, filename: str, content: bytes, mime_type: str | None = None) -> tuple[str, int]:
        text = extract_text(filename, content)
        chunk_specs = recursive_chunk(text)
        document_id = str(uuid4())
        chunks = [
            Chunk(
                chunk_id=str(uuid4()),
                document_id=document_id,
                source=filename,
                text=chunk_text,
                metadata=build_metadata(
                    filename,
                    chunk_index=index,
                    char_start=start,
                    char_end=end,
                    mime_type=mime_type,
                ),
            )
            for index, (chunk_text, start, end) in enumerate(chunk_specs)
        ]
        self.store.upsert_document(document_id, filename, chunks)
        return document_id, len(chunks)
