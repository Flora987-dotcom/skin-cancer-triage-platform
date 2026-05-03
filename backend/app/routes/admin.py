from fastapi import APIRouter


router = APIRouter()


@router.get("/users")
def list_users():
    return [
        {"id": 1, "name": "Demo Patient", "role": "patient"},
        {"id": 2, "name": "Dr. Priya", "role": "doctor"},
    ]


@router.get("/analytics")
def analytics():
    return {
        "total_cases": 12,
        "high_risk_cases": 3,
        "avg_review_time_hours": 6.2,
    }


@router.get("/audit-logs")
def audit_logs():
    return [
        {"action": "case_created", "user_id": 1},
        {"action": "doctor_reviewed_case", "user_id": 2},
    ]
