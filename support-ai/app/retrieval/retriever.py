from __future__ import annotations

from ..storage.vector_store import InMemoryVectorStore


class Retriever:
    def __init__(self, store: InMemoryVectorStore) -> None:
        self.store = store

    def search(self, session_id: str, question: str, top_k: int = 4):
        return self.store.search(session_id, question, top_k)
