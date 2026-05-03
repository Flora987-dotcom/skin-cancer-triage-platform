from pydantic import BaseModel


class ReviewRequest(BaseModel):
    review_decision: str
    notes: str
