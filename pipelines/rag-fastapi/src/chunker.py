def chunk_text(text: str, size: int = 300, overlap: int = 50) -> list[str]:
    """Split text into overlapping character windows aligned on spaces."""
    if len(text) <= size:
        return [text.strip()] if text.strip() else []
    chunks = []
    start = 0
    step = max(1, size - overlap)
    while start < len(text):
        end = min(len(text), start + size)
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end == len(text):
            break
        start += step
    return chunks
