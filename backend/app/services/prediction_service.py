import httpx

from app.config import settings


async def predict_case(case_id: int) -> dict:
    async with httpx.AsyncClient(timeout=20.0) as client:
        response = await client.post(
            f"{settings.ai_service_url}/predict",
            json={"case_id": case_id, "image_path": f"uploads/case_{case_id}.jpg"},
        )
        response.raise_for_status()
        return response.json()
