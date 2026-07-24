from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from hashlib import blake2b
from threading import RLock
from typing import Iterable

from qdrant_client import QdrantClient
from qdrant_client.http import models as qm

from ..models import Chunk


@dataclass(frozen=True)
class SearchHit:
    chunk: Chunk
    score: float


class QdrantVectorStore:
    def __init__(
        self,
        collection_name: str = 'kb_chunks',
        url: str | None = None,
        api_key: str | None = None,
        vector_size: int = 256,
    ) -> None:
        self.collection_name = collection_name
        self.vector_size = vector_size
        self._lock = RLock()
        self.client = QdrantClient(url=url, api_key=api_key) if url else QdrantClient(':memory:')
        self._ensure_collection()

    def _ensure_collection(self) -> None:
        with self._lock:
            collections = {c.name for c in self.client.get_collections().collections}
            if self.collection_name in collections:
                return
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=qm.VectorParams(size=self.vector_size, distance=qm.Distance.COSINE),
            )

    def _embed(self, text: str) -> list[float]:
        vector = [0.0] * self.vector_size
        tokens = [token for token in ''.join(ch.lower() if ch.isalnum() else ' ' for ch in text).split() if token]
        if not tokens:
            return vector
        for token in tokens:
            bucket = int.from_bytes(blake2b(token.encode('utf-8'), digest_size=4).digest(), 'big') % self.vector_size
            vector[bucket] += 1.0
        norm = sum(value * value for value in vector) ** 0.5
        if not norm:
            return vector
        return [value / norm for value in vector]

    def upsert_document(self, document_id: str, filename: str, chunks: Iterable[Chunk]) -> tuple[str, int]:
        now = datetime.now(timezone.utc).isoformat()
        chunk_list = list(chunks)
        points = []
        for chunk in chunk_list:
            payload = {
                'chunk_id': chunk.chunk_id,
                'document_id': document_id,
                'source': filename,
                'text': chunk.text,
                'metadata': {**chunk.metadata, 'indexed_at': now},
            }
            points.append(
                qm.PointStruct(
                    id=chunk.chunk_id,
                    vector=self._embed(chunk.text),
                    payload=payload,
                )
            )
        if points:
            self.client.upsert(collection_name=self.collection_name, points=points)
        return document_id, len(chunk_list)

    def search(self, document_id: str, question: str, top_k: int = 4) -> list[SearchHit]:
        results = self.client.search(
            collection_name=self.collection_name,
            query_vector=self._embed(question),
            limit=top_k,
            query_filter=qm.Filter(
                must=[qm.FieldCondition(key='document_id', match=qm.MatchValue(value=document_id))]
            ),
        )
        hits: list[SearchHit] = []
        for item in results:
            payload = item.payload or {}
            metadata = payload.get('metadata') or {}
            chunk = Chunk(
                chunk_id=str(payload.get('chunk_id', item.id)),
                document_id=str(payload.get('document_id', document_id)),
                source=str(payload.get('source', 'unknown')),
                text=str(payload.get('text', '')),
                metadata=dict(metadata),
            )
            hits.append(SearchHit(chunk=chunk, score=float(item.score or 0.0)))
        return hits

    def delete_document(self, document_id: str) -> bool:
        count_filter = qm.Filter(must=[qm.FieldCondition(key='document_id', match=qm.MatchValue(value=document_id))])
        before = self.client.count(collection_name=self.collection_name, count_filter=count_filter).count
        self.client.delete(
            collection_name=self.collection_name,
            points_selector=qm.FilterSelector(filter=count_filter),
        )
        after = self.client.count(collection_name=self.collection_name, count_filter=count_filter).count
        return before > 0 and after == 0
