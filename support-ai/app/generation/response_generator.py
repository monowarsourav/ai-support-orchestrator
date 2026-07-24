from __future__ import annotations

import httpx

from .llm_client import LLMClient
from .prompt_builder import load_prompt


class ResponseGenerator:
    def __init__(self, client: LLMClient | None = None) -> None:
        self.client = client or LLMClient()
        self.system_prompt = load_prompt("system_prompt.v2.txt")

    async def generate(self, question: str, context: str) -> str:
        if not self.client.api_key:
            return f"Question: {question}\n\nContext preview:\n{context[:1200].strip()}"
        payload = {
            "model": self.client.model,
            "messages": [
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": f"Context:\n{context}\n\nQuestion:\n{question}"},
            ],
            "temperature": 0.1,
        }
        headers = {"Authorization": f"Bearer {self.client.api_key}"}
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(f"{self.client.base_url}/chat/completions", json=payload, headers=headers)
            response.raise_for_status()
            data = response.json()
        return data["choices"][0]["message"]["content"]
