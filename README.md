# Docker ML Pipelines

Reference templates and architectural notes for packaging reproducible Machine Learning training, batch inference, and API serving pipelines in Docker containers.

## Goals

- Deterministic Python environments with pinned dependencies
- Multi-stage builds to minimize final inference image footprint
- Clean separation between model artifacts, feature pipelines, and HTTP serving
