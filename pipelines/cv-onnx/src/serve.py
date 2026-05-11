import io
import numpy as np
from fastapi import FastAPI, File, UploadFile
from PIL import Image
from .schemas import VisionStats

app = FastAPI(title='CV ONNX Service')


@app.get('/healthz')
def healthz():
    return {'status': 'ok'}


@app.post('/inspect', response_model=VisionStats)
async def inspect_image(file: UploadFile = File(...)):
    raw = await file.read()
    img = Image.open(io.BytesIO(raw)).convert('RGB')
    arr = np.asarray(img, dtype=np.float32)
    return VisionStats(width=img.width, height=img.height, mean_rgb=[round(float(x), 2) for x in arr.mean(axis=(0, 1))])
