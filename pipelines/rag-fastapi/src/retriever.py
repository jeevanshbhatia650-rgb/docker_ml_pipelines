import re


def tokenize(text: str) -> set[str]:
    return set(re.findall(r'[a-z0-9]+', text.lower()))


def rank_chunks(query: str, chunks: list[str], top_k: int = 3) -> list[tuple[int, float, str]]:
    q_tokens = tokenize(query)
    scored = []
    for idx, ch in enumerate(chunks):
        c_tokens = tokenize(ch)
        score = len(q_tokens & c_tokens) / max(1, len(q_tokens))
        scored.append((idx, round(score, 4), ch))
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[:top_k]
