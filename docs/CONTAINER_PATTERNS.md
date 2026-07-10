# Container Patterns for ML

## Multi-Stage Builds

1. **Builder stage**: Install build-essential compilers, create a virtual environment or wheelhouse, and pre-compile bytecode.
2. **Runtime stage**: Copy only the virtual environment and serialized model artifacts into `python:3.12-slim`.
3. **Non-root user**: Always run the inference server under a dedicated non-privileged user (`uid 1000`).

## Caching Tips

- Copy `pyproject.toml` / `requirements.txt` before application code so dependency layers stay cached across code edits.
- Bake small embedding or ONNX models during image build if deploying to ephemeral storage hosts.
