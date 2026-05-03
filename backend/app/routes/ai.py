from fastapi import APIRouter, HTTPException

from app.services.prediction_service import predict_case


router = APIRouter()


@router.post("/predict/{case_id}")
async def predict(case_id: int):
    try:
        return await predict_case(case_id)
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"AI service unavailable: {exc}") from exc


@router.get("/prediction/{case_id}")
def latest_prediction(case_id: int):
    return {
        "case_id": case_id,
        "predicted_class": "bkl",
        "confidence": 84.2,
        "triage_level": "Medium Risk",
        "model_version": "demo-v1",
    }
