from pathlib import Path

import numpy as np
from PIL import Image


IMAGE_SIZE = (224, 224)


def prepare_image(image_path: str) -> np.ndarray:
    image = Image.open(Path(image_path)).convert("RGB")
    image = image.resize(IMAGE_SIZE)
    array = np.asarray(image, dtype=np.float32) / 255.0
    return np.expand_dims(array, axis=0)
