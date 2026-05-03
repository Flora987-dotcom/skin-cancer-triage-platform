from app.utils.file_upload import save_uploaded_file


def store_case_image(case_id: int, filename: str) -> dict:
    return {
        "case_id": case_id,
        "file_url": save_uploaded_file(filename),
        "quality_score": 0.87,
        "message": "Image stored successfully",
    }
