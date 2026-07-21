from __future__ import annotations

import os

import httpx


class GrokClient:
    def __init__(self) -> None:
        self.api_key = os.getenv("XAI_API_KEY", "")
        self.base_url = os.getenv("XAI_BASE_URL", "https://api.x.ai/v1").rstrip("/")
        self.model = os.getenv("XAI_MODEL", "grok-2-latest")

    async def answer(self, question: str, context: str) -> str:
        if not self.api_key:
            return self._fallback_answer(question, context)

        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": "You are a helpful RAG assistant. Answer only from the provided context when possible."},
                {"role": "user", "content": f"Context:\n{context}\n\nQuestion:\n{question}"},
            ],
            "temperature": 0.2,
        }

        headers = {"Authorization": f"Bearer {self.api_key}"}
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(f"{self.base_url}/chat/completions", json=payload, headers=headers)
            response.raise_for_status()
            data = response.json()
        return data["choices"][0]["message"]["content"]

    def _fallback_answer(self, question: str, context: str) -> str:
        preview = context[:1200].strip()
        return (
            "Grok API key not configured, so this is a local fallback answer.\n\n"
            f"Question: {question}\n\n"
            f"Relevant context preview:\n{preview}"
        )
