import math

import mediapipe as mp
import numpy as np

from app.ai.image_processing import bytes_to_rgb_array
from app.ai.postprocessing import build_result

# Puntos del ojo en el orden p1..p6 de la fórmula del EAR
RIGHT_EYE = [33, 160, 158, 133, 153, 144]
LEFT_EYE = [362, 385, 387, 263, 373, 380]
# Boca: comisuras (78, 308) y labios interiores (13 arriba, 14 abajo)
MOUTH_LEFT, MOUTH_RIGHT, LIP_TOP, LIP_BOTTOM = 78, 308, 13, 14


def _dist(a, b) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def _pt(landmarks, index, w, h):
    return (landmarks[index].x * w, landmarks[index].y * h)


def eye_aspect_ratio(landmarks, indices, w, h) -> float:
    p1, p2, p3, p4, p5, p6 = [_pt(landmarks, i, w, h) for i in indices]
    return (_dist(p2, p6) + _dist(p3, p5)) / (2.0 * _dist(p1, p4))


def mouth_aspect_ratio(landmarks, w, h) -> float:
    vertical = _dist(_pt(landmarks, LIP_TOP, w, h), _pt(landmarks, LIP_BOTTOM, w, h))
    horizontal = _dist(_pt(landmarks, MOUTH_LEFT, w, h), _pt(landmarks, MOUTH_RIGHT, w, h))
    return vertical / horizontal


def measure_face(landmarker, rgb: np.ndarray) -> dict:
    """Detecta el rostro y calcula EAR (ojos) y MAR (boca)."""
    h, w = rgb.shape[:2]
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(rgb))
    result = landmarker.detect(mp_image)

    if not result.face_landmarks:
        return {"face_detected": False}

    lm = result.face_landmarks[0]
    ear = (eye_aspect_ratio(lm, RIGHT_EYE, w, h) + eye_aspect_ratio(lm, LEFT_EYE, w, h)) / 2
    mar = mouth_aspect_ratio(lm, w, h)
    return {"face_detected": True, "ear": ear, "mar": mar}


def analyze_image_bytes(landmarker, image_bytes: bytes) -> dict:
    """Pipeline completo: bytes de imagen -> resultado final."""
    rgb = bytes_to_rgb_array(image_bytes)
    measures = measure_face(landmarker, rgb)
    return build_result(measures)