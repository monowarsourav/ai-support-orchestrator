from __future__ import annotations

from ..storage.vector_store import QdrantVectorStore


class Retriever:
    def __init__(self, store: QdrantVectorStore) -> None:
        self.store = store

    def search(self, document_id: str, question: str, top_k: int = 4):
        return self.store.search(document_id, question, top_k)
