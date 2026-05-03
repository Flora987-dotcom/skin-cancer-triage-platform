from fastapi import FastAPI
from pydantic import BaseModel

from inference import run_inference


app = FastAPI(title="Skin Cancer AI Service", version="1.0.0")


class PredictRequest(BaseModel):
    case_id: int
    image_path: str


@app.get("/")
def root():
    return {"message": "Skin Cancer AI Service"}


@app.post("/predict")
def predict(payload: PredictRequest):
    result = run_inference(payload.image_path)
    return {"case_id": payload.case_id, **result}
