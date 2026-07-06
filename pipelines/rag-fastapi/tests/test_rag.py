from src.chunker import chunk_text
from src.retriever import rank_chunks


def test_chunk_and_rank():
    chunks = chunk_text('Docker ML pipelines use multi-stage builds for speed.', size=30, overlap=5)
    hits = rank_chunks('multi-stage builds', chunks, top_k=2)
    assert len(hits) >= 1
    assert hits[0][1] > 0
