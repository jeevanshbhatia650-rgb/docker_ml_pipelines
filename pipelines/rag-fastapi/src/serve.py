from fastapi import FastAPI
from .retriever import rank_chunks
from .schemas import QueryRequest, SourceHit

CORPUS = [
    'Multi-stage Docker builds keep ML inference images minimal.',
    'Use healthz probes to ensure models are loaded before routing traffic.',
    'Keep API keys out of Docker layers using runtime environment variables.',
]

app = FastAPI(title='RAG FastAPI Service')


@app.get('/healthz')
def healthz():
    return {'status': 'ok'}


@app.post('/query', response_model=list[SourceHit])
def query(req: QueryRequest):
    hits = rank_chunks(req.question, CORPUS, top_k=req.top_k)
    return [SourceHit(doc_id=f'doc-{i}', score=s, excerpt=txt) for i, s, txt in hits]
