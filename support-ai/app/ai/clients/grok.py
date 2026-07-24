from __future__ import annotations

import httpx

from ..core.settings import AISettings, load_ai_settings
from ..prompts import load_prompt


class GroqClient:
    def __init__(self, settings: AISettings | None = None) -> None:
        self.settings = settings or load_ai_settings()
        self.system_prompt = load_prompt()

    async def answer(self, question: str, context: str) -> str:
        if not self.settings.api_key:
            return self._fallback_answer(question, context)

        payload = {
            "model": self.settings.model,
            "messages": [
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": f"Context:\n{context}\n\nQuestion:\n{question}"},
            ],
            "temperature": 0.1,
        }

        headers = {"Authorization": f"Bearer {self.settings.api_key}"}
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(f"{self.settings.base_url}/chat/completions", json=payload, headers=headers)
            response.raise_for_status()
            data = response.json()
        return data["choices"][0]["message"]["content"]

    def _fallback_answer(self, question: str, context: str) -> str:
        preview = context[:1200].strip()
        return (
            "Groq API key not configured, so this is a local fallback answer.\n\n"
            f"Question: {question}\n\n"
            f"Relevant context preview:\n{preview}"
        )
