import hashlib
import numpy as np


def hash_embed(text: str, dim: int = 64) -> list[float]:
    """Deterministic normalized bag-of-trigrams projection for offline/CI testing."""
    vec = np.zeros(dim, dtype=np.float32)
    lowered = text.lower().strip()
    for i in range(max(1, len(lowered) - 2)):
        gram = lowered[i : i + 3]
        idx = int(hashlib.blake2b(gram.encode(), digest_size=4).hexdigest(), 16) % dim
        vec[idx] += 1.0
    norm = float(np.linalg.norm(vec)) or 1.0
    return (vec / norm).round(6).tolist()
