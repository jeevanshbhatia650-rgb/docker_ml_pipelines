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

## Available Pipelines

| Pipeline | Port | Description |
|---|---|---|
| [`tabular-sklearn`](pipelines/tabular-sklearn) | `8000` | GradientBoosting classifier + FastAPI |
| [`nlp-embeddings`](pipelines/nlp-embeddings) | `8001` | Normalized dense embeddings + cosine similarity |
| [`cv-onnx`](pipelines/cv-onnx) | `8002` | ImageNet tensor preprocessing + inspection API |
| [`rag-fastapi`](pipelines/rag-fastapi) | `8003` | Chunker + retriever + grounded prompt builder |
| [`anomaly-isolation`](pipelines/anomaly-isolation) | `8004` | Streaming z-score anomaly detector |

## Quick Start

```bash
docker compose up --build
```
