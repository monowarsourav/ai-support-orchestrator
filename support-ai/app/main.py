from __future__ import annotations

from fastapi import FastAPI

from .api.routes.chat import router as chat_router
from .api.routes.documents import router as documents_router
from .api.routes.health import router as health_router
from .core.logging import configure_logging

configure_logging()

app = FastAPI(title='AI Support Orchestrator', version='0.2.0')
app.include_router(health_router)
app.include_router(documents_router)
app.include_router(chat_router)
