from __future__ import annotations

from fastapi import Depends

from ..generation.llm_client import LLMClient
from ..retrieval.retriever import Retriever
from ..storage.vector_store import InMemoryVectorStore

_store = InMemoryVectorStore()
_retriever = Retriever(_store)
_llm = LLMClient()


def get_vector_store() -> InMemoryVectorStore:
    return _store


def get_retriever() -> Retriever:
    return _retriever


def get_llm_client() -> LLMClient:
    return _llm
