from __future__ import annotations

from dataclasses import dataclass, field
from math import sqrt
from threading import RLock
from typing import Iterable
from uuid import uuid4

from ..models import Chunk


def tokenize(text: str) -> list[str]:
    return [token for token in "".join(ch.lower() if ch.isalnum() else " " for ch in text).split() if token]


def embed(text: str) -> dict[str, float]:
    vector: dict[str, float] = {}
    for token in tokenize(text):
        vector[token] = vector.get(token, 0.0) + 1.0
    return vector


def cosine_similarity(left: dict[str, float], right: dict[str, float]) -> float:
    if not left or not right:
        return 0.0
    dot = sum(left[token] * right[token] for token in left.keys() & right.keys())
    left_norm = sqrt(sum(value * value for value in left.values()))
    right_norm = sqrt(sum(value * value for value in right.values()))
    if not left_norm or not right_norm:
        return 0.0
    return dot / (left_norm * right_norm)


class InMemoryVectorStore:
    def __init__(self) -> None:
        self._lock = RLock()
        self._sessions: dict[str, list[Chunk]] = {}

    def create_session(self, filename: str, chunks: Iterable[str]) -> str:
        session_id = str(uuid4())
        records = [
            Chunk(
                chunk_id=str(uuid4()),
                document_id=session_id,
                source=filename,
                text=chunk,
                embedding=embed(chunk),
            )
            for chunk in chunks
        ]
        with self._lock:
            self._sessions[session_id] = records
        return session_id

    def get_chunks(self, session_id: str) -> list[Chunk]:
        with self._lock:
            return list(self._sessions.get(session_id, []))

    def search(self, session_id: str, question: str, top_k: int = 4) -> list[tuple[Chunk, float]]:
        chunks = self.get_chunks(session_id)
        if not chunks:
            return []
        query_embedding = embed(question)
        scored = [(chunk, cosine_similarity(query_embedding, chunk.embedding)) for chunk in chunks]
        scored.sort(key=lambda item: item[1], reverse=True)
        return scored[:top_k]
