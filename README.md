# Skin Cancer Triage Platform Starter

This is a full-stack starter architecture for turning the academic skin cancer triage demo into a production-style platform.

## Modules

- `frontend/`: React-style single-page app starter
- `backend/`: FastAPI backend with auth, patient, doctor, admin, and AI routes
- `ai_service/`: independent inference microservice
- `database/`: PostgreSQL schema and sample seed data
- `docs/`: architecture, API, deployment, and clinical safety notes

## Local Development

### Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### AI Service

```bash
cd ai_service
pip install -r requirements.txt
uvicorn app:app --reload --port 8001
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## Notes

- Some routes use demo data so the starter stays lightweight.
- The AI service falls back to demo inference if no trained model exists.
- This code is for academic and prototype use only.
