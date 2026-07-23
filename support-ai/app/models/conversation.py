from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ConversationMessage:
    role: str
    content: str


@dataclass
class Conversation:
    conversation_id: str
    messages: list[ConversationMessage] = field(default_factory=list)
