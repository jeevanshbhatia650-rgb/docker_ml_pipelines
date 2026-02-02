import joblib
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from .config import MODEL_PATH
from .schemas import TabularPrediction, TabularRequest

state = {}


@asynccontextmanager
async def lifespan(_: FastAPI):
    if MODEL_PATH.exists():
        state['model'] = joblib.load(MODEL_PATH)
    yield
    state.clear()


app = FastAPI(title='Tabular ML Service', lifespan=lifespan)


@app.get('/healthz')
def healthz():
    return {'status': 'ok', 'model_loaded': 'model' in state}


@app.post('/predict', response_model=TabularPrediction)
def predict(req: TabularRequest):
    model = state.get('model')
    if model is None:
        raise HTTPException(status_code=503, detail='Model not loaded')
    proba = float(model.predict_proba([req.features])[0][1])
    return TabularPrediction(label=int(proba >= 0.5), probability=round(proba, 4))
