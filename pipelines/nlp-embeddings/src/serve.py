from fastapi import FastAPI
from .embedder import hash_embed
from .schemas import EmbedRequest, EmbedResponse

app = FastAPI(title='NLP Embeddings Service')


@app.get('/healthz')
def healthz():
    return {'status': 'ok'}


@app.post('/embed', response_model=EmbedResponse)
def embed(req: EmbedRequest):
    vectors = [hash_embed(t) for t in req.texts]
    return EmbedResponse(vectors=vectors, dim=len(vectors[0]))
