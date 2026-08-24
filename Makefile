.PHONY: up down test

up:
	docker compose up --build -d

down:
	docker compose down

test:
	python -m pytest pipelines/tabular-sklearn/tests pipelines/nlp-embeddings/tests pipelines/cv-onnx/tests pipelines/rag-fastapi/tests pipelines/anomaly-isolation/tests
