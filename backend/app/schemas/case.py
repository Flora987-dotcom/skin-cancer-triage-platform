from typing import Optional

from pydantic import BaseModel


class CaseCreate(BaseModel):
    symptoms: str
    lesion_duration: str
    itching: bool = False
    bleeding: bool = False
    family_history: bool = False


class ImageUploadResponse(BaseModel):
    case_id: int
    file_url: str
    quality_score: float
    message: str


class CaseDetail(BaseModel):
    id: int
    patient_name: str
    symptoms: str
    lesion_duration: str
    status: str
    latest_prediction: Optional[dict] = None
