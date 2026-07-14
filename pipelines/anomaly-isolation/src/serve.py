from fastapi import FastAPI
from .detector import detect_zscore
from .schemas import AnomalyReport, MetricSeries

app = FastAPI(title='Anomaly Detection Service')


@app.get('/healthz')
def healthz():
    return {'status': 'ok'}


@app.post('/detect', response_model=AnomalyReport)
def detect(req: MetricSeries):
    idxs, max_z = detect_zscore(req.values, threshold=req.z_threshold)
    return AnomalyReport(anomaly_indices=idxs, max_z=max_z)
