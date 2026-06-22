def build_grounded_prompt(question: str, excerpts: list[str]) -> str:
    context = '\n'.join(f'[{i+1}] {ex}' for i, ex in enumerate(excerpts))
    return f'Answer strictly from the sources below.\n\nSources:\n{context}\n\nQuestion: {question}'
