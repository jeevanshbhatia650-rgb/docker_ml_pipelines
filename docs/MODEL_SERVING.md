# Model Serving Pattern

## FastAPI + Uvicorn

- Load models once inside FastAPI's `lifespan` context manager rather than per request.
- Expose `/healthz` returning `200 OK` only after model weights are ready in memory.
- Validate all feature payloads with Pydantic v2 schemas.
- Run inference with bounded worker counts matching container CPU quotas.
