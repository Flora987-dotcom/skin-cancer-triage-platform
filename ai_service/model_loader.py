from pathlib import Path

from tensorflow.keras.models import load_model


MODEL_PATH = Path(__file__).resolve().parent / "models" / "skin_cancer_model.h5"
_cached_model = None


def get_model():
    global _cached_model
    if _cached_model is None and MODEL_PATH.exists():
        _cached_model = load_model(MODEL_PATH)
    return _cached_model
