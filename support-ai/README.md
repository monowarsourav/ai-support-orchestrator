# Backend APIs

## Run

```bash
uvicorn app.main:app --reload --app-dir backend
```

## Endpoints

- `POST /api/upload`
  - multipart form field: `file`
- `POST /api/qa`
  - body:

```json
{
  "session_id": "...",
  "question": "...",
  "top_k": 4
}
```

## Env

- `XAI_API_KEY`
- `XAI_BASE_URL` default `https://api.x.ai/v1`
- `XAI_MODEL` default `grok-2-latest`
