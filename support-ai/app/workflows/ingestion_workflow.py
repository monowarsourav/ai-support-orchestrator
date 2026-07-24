from __future__ import annotations

from ..ingestion.parsers.text_parser import extract_text
from ..ingestion.chunkers.recursive_chunker import recursive_chunk
from ..storage.vector_store import InMemoryVectorStore


class IngestionWorkflow:
    def __init__(self, store: InMemoryVectorStore) -> None:
        self.store = store

    def ingest(self, filename: str, content: bytes) -> tuple[str, int]:
        text = extract_text(filename, content)
        chunks = recursive_chunk(text)
        session_id = self.store.create_session(filename, chunks)
        return session_id, len(chunks)
