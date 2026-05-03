from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import admin, ai, auth, doctor, patient


app = FastAPI(
    title="Skin Cancer Triage Platform API",
    description="Starter backend for patient submissions, AI triage, and doctor review.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(patient.router, prefix="/api/patient", tags=["patient"])
app.include_router(doctor.router, prefix="/api/doctor", tags=["doctor"])
app.include_router(ai.router, prefix="/api/ai", tags=["ai"])
app.include_router(admin.router, prefix="/api/admin", tags=["admin"])


@app.get("/")
def root():
    return {"message": "Skin Cancer Triage Platform API", "docs": "/docs"}
