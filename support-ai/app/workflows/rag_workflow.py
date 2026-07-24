from __future__ import annotations

from ..generation.guardrails import is_safe_answer
from ..generation.response_generator import ResponseGenerator


class RagWorkflow:
    def __init__(self, generator: ResponseGenerator | None = None) -> None:
        self.generator = generator or ResponseGenerator()

    async def answer(self, question: str, context: str) -> str:
        answer = await self.generator.generate(question, context)
        return answer if is_safe_answer(answer) else "No answer generated."
