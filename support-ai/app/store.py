from __future__ import annotations

from dataclasses import dataclass, field
from math import sqrt
from threading import RLock
from typing import Iterable
from uuid import uuid4


def _tokenize(text: str) -> list[str]:
    return [token for token in "".join(ch.lower() if ch.isalnum() else " " for ch in text).split() if token]


def _embed(text: str) -> dict[str, float]:
    tokens = _tokenize(text)
    vector: dict[str, float] = {}
    for token in tokens:
        vector[token] = vector.get(token, 0.0) + 1.0
    return vector


def _cosine_similarity(left: dict[str, float], right: dict[str, float]) -> float:
    if not left or not right:
        return 0.0
    dot = sum(left[token] * right[token] for token in left.keys() & right.keys())
    left_norm = sqrt(sum(value * value for value in left.values()))
    right_norm = sqrt(sum(value * value for value in right.values()))
    if not left_norm or not right_norm:
        return 0.0
    return dot / (left_norm * right_norm)


def chunk_text(text: str, chunk_size: int = 900, overlap: int = 150) -> list[str]:
    clean = " ".join(text.split())
    if not clean:
        return []
    chunks: list[str] = []
    start = 0
    while start < len(clean):
        end = min(len(clean), start + chunk_size)
        chunks.append(clean[start:end])
        if end == len(clean):
            break
        start = max(0, end - overlap)
    return chunks


@dataclass
class ChunkRecord:
    chunk_id: str
    source: str
    text: str
    embedding: dict[str, float] = field(repr=False)


@dataclass
class SessionRecord:
    session_id: str
    filename: str
    chunks: list[ChunkRecord]


class InMemoryVectorStore:
    def __init__(self) -> None:
        self._lock = RLock()
        self._sessions: dict[str, SessionRecord] = {}

    def create_session(self, filename: str, chunks: Iterable[str]) -> SessionRecord:
        session_id = str(uuid4())
        records = [
            ChunkRecord(
                chunk_id=str(uuid4()),
                source=filename,
                text=chunk,
                embedding=_embed(chunk),
            )
            for chunk in chunks
        ]
        session = SessionRecord(session_id=session_id, filename=filename, chunks=records)
        with self._lock:
            self._sessions[session_id] = session
        return session

    def get_session(self, session_id: str) -> SessionRecord | None:
        with self._lock:
            return self._sessions.get(session_id)

    def search(self, session_id: str, question: str, top_k: int = 4) -> list[tuple[ChunkRecord, float]]:
        session = self.get_session(session_id)
        if not session:
            return []
        query_embedding = _embed(question)
        scored = [(chunk, _cosine_similarity(query_embedding, chunk.embedding)) for chunk in session.chunks]
        scored.sort(key=lambda item: item[1], reverse=True)
        return scored[:top_k]
