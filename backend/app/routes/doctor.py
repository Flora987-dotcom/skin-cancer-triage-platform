from fastapi import APIRouter

from app.schemas.review import ReviewRequest
from app.services.case_service import get_case, list_cases


router = APIRouter()


@router.get("/cases")
def doctor_cases():
    return list_cases()


@router.get("/cases/{case_id}")
def doctor_case_detail(case_id: int):
    case = get_case(case_id)
    if not case:
        return {"message": "Case not found"}
    return {
        **case,
        "latest_prediction": {
            "predicted_class": "mel",
            "confidence": 91.4,
            "triage_level": "High Risk",
            "model_version": "demo-v1",
        },
    }


@router.post("/cases/{case_id}/review")
def review_case(case_id: int, payload: ReviewRequest):
    return {
        "case_id": case_id,
        "doctor_id": 2,
        "review_decision": payload.review_decision,
        "notes": payload.notes,
    }


@router.put("/cases/{case_id}/status")
def update_status(case_id: int, status: str):
    return {"case_id": case_id, "status": status}
