from fastapi import APIRouter, File, UploadFile

from app.schemas.case import CaseCreate
from app.services.case_service import create_case, get_case, list_cases
from app.services.image_service import store_case_image


router = APIRouter()


@router.post("/cases")
def create_patient_case(payload: CaseCreate):
    return create_case(payload.model_dump())


@router.get("/cases")
def get_patient_cases():
    return list_cases()


@router.get("/cases/{case_id}")
def get_patient_case(case_id: int):
    return get_case(case_id)


@router.post("/cases/{case_id}/images")
async def upload_case_image(case_id: int, image: UploadFile = File(...)):
    return store_case_image(case_id, image.filename)
