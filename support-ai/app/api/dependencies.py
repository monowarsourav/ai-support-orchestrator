from __future__ import annotations

import os

from ..generation.llm_client import LLMClient
from ..retrieval.retriever import Retriever
from ..storage.vector_store import QdrantVectorStore

_store = QdrantVectorStore(
    collection_name=os.getenv('QDRANT_COLLECTION', 'kb_chunks'),
    url=os.getenv('QDRANT_URL'),
    api_key=os.getenv('QDRANT_API_KEY'),
)
_retriever = Retriever(_store)
_llm = LLMClient()


def get_vector_store() -> QdrantVectorStore:
    return _store


def get_retriever() -> Retriever:
    return _retriever


def get_llm_client() -> LLMClient:
    return _llm
