from pathlib import Path


UPLOAD_DIR = Path(__file__).resolve().parents[2] / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)


def save_uploaded_file(filename: str) -> str:
    return str(UPLOAD_DIR / filename)
