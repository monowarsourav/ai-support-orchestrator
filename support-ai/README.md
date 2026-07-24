# AI Support Orchestrator

Production-style RAG backend with Qdrant, metadata-aware chunking, and separate APIs for question answering, knowledge-base upload, and knowledge-base deletion.

## APIs

- `POST /api/kb/upload`
- `DELETE /api/kb/{document_id}`
- `POST /api/qa`

## Production RAG flow

1. Upload a knowledge-base document through `POST /api/kb/upload`.
2. Extract text from the file type.
3. Normalize and chunk the text with overlap.
4. Attach metadata to every chunk, including source filename, chunk index, char offsets, mime type, and timestamps.
5. Generate a vector for each chunk and persist the chunks in Qdrant.
6. Ask a question through `POST /api/qa` with the `document_id` returned from upload.
7. Retrieve only the chunks that belong to that document, then build grounded context from their text and metadata.
8. Generate the answer with the LLM and return citations.
9. Delete a knowledge base document through `DELETE /api/kb/{document_id}` when the content should be removed from Qdrant.

## Env

- `GROQ_API_KEY`
- `GROQ_BASE_URL` default `https://api.x.ai/v1`
- `GROQ_MODEL` default `llama-3.1-70b-versatile`
- `QDRANT_URL` optional, for server mode
- `QDRANT_API_KEY` optional, for Qdrant Cloud
- `QDRANT_COLLECTION` default `kb_chunks`

## Local config

- Copy .env.example to .env for local development.
- Keep .env out of git; it is ignored by .gitignore.

