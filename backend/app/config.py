from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = "Skin Cancer Triage Platform"
    secret_key: str = "change-this-in-production"
    jwt_algorithm: str = "HS256"
    token_expiry_minutes: int = 60
    database_url: str = "postgresql://triage_user:triage_password@localhost:5432/skin_triage"
    ai_service_url: str = "http://localhost:8001"


settings = Settings()
