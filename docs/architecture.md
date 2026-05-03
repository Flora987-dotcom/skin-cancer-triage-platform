# Architecture

## Core Services

- `frontend`: patient, doctor, and admin web UI
- `backend`: API gateway and business logic
- `ai_service`: image preprocessing and lesion triage inference
- `database`: relational storage for users, cases, predictions, and reviews
- `object storage`: stores uploaded lesion images

## Request Flow

1. Patient logs in and submits case details.
2. Patient uploads lesion images.
3. Backend stores metadata and forwards case to AI service.
4. AI service returns class, confidence, and triage recommendation.
5. Doctor dashboard prioritizes high-risk cases.
6. Doctor finalizes review and patient sees the updated result.
