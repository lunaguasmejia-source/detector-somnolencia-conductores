import io

import numpy as np
from PIL import Image, ImageOps

MAX_WIDTH = 640  # reducir el tamaño acelera la inferencia en CPU


def bytes_to_rgb_array(image_bytes: bytes) -> np.ndarray:
    """Convierte los bytes de una imagen en un arreglo RGB listo para el modelo."""
    try:
        img = Image.open(io.BytesIO(image_bytes))
        img = ImageOps.exif_transpose(img).convert("RGB")
    except Exception as exc:
        raise ValueError("No se pudo leer la imagen enviada") from exc

    if img.width > MAX_WIDTH:
        ratio = MAX_WIDTH / img.width
        img = img.resize((MAX_WIDTH, int(img.height * ratio)))

    return np.array(img)