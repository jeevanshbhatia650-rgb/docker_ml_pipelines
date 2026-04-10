from src.embedder import hash_embed
from src.index import cosine_sim


def test_self_similarity_is_one():
    v = hash_embed('smartthings washer error e3')
    assert abs(cosine_sim(v, v) - 1.0) < 1e-4
