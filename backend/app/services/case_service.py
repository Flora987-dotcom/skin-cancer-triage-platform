DEMO_CASES = [
    {
        "id": 1,
        "patient_name": "Demo Patient",
        "symptoms": "Irregular dark mole with mild itching",
        "lesion_duration": "3 months",
        "status": "submitted",
    }
]


def create_case(payload: dict) -> dict:
    case_id = len(DEMO_CASES) + 1
    case = {
        "id": case_id,
        "patient_name": "Current Patient",
        "status": "submitted",
        **payload,
    }
    DEMO_CASES.append(case)
    return case


def list_cases() -> list[dict]:
    return DEMO_CASES


def get_case(case_id: int) -> dict | None:
    return next((case for case in DEMO_CASES if case["id"] == case_id), None)
