# Docker ML Pipelines

Reference templates and architectural notes for packaging reproducible Machine Learning training, batch inference, and API serving pipelines in Docker containers.

## Goals

- Deterministic Python environments with pinned dependencies
- Multi-stage builds to minimize final inference image footprint
- Clean separation between model artifacts, feature pipelines, and HTTP serving

## Container Workflow

```
Data Ingest -> Feature Prep -> Model Training -> Artifact Export -> Multi-Stage Inference Image
```

## Documentation

- [`docs/CONTAINER_PATTERNS.md`](docs/CONTAINER_PATTERNS.md) — Multi-stage Python ML Dockerfile best practices
- [`docs/MODEL_SERVING.md`](docs/MODEL_SERVING.md) — FastAPI + Uvicorn serving & healthcheck guidelines
