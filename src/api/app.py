from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from .inference import run_audio_inference
from pydantic import BaseModel
import io

app = FastAPI(title='BeeSense API')

class Hive(BaseModel):
    id: str
    location: str = None
    notes: str = None

# health
@app.get('/health')
def health():
    return {'status':'ok'}

# simple hive registration (in-memory)
hives = {}

@app.post('/hives')
def create_hive(h: Hive):
    if h.id in hives:
        raise HTTPException(status_code=400, detail='Hive already exists')
    hives[h.id] = h.dict()
    return JSONResponse(status_code=201, content=h.dict())

@app.get('/hives/{hive_id}')
def get_hive(hive_id: str):
    if hive_id not in hives:
        raise HTTPException(status_code=404, detail='Not found')
    return hives[hive_id]

# audio inference endpoint
@app.post('/infer/audio')
async def infer_audio(file: UploadFile = File(...)):
    data = await file.read()
    preds = run_audio_inference(data)
    return {'predictions': preds}
