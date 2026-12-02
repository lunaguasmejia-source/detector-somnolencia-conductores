# Umbrales: se ajustan probando con fotos reales
EAR_THRESHOLD = 0.21   # por debajo: ojos cerrados
EAR_HIGH = 0.18        # por debajo: cierre muy marcado
MAR_THRESHOLD = 0.6    # por encima: bostezo


def build_result(measures: dict) -> dict:
    """Convierte las medidas (EAR, MAR) en el resultado final de la API."""
    if not measures["face_detected"]:
        return {
            "alert": False,
            "face_detected": False,
            "eye_state": "unknown",
            "ear_ratio": None,
            "mar_ratio": None,
            "yawning": False,
            "risk_level": "UNKNOWN",
            "confidence": 0.0,
        }

    ear = measures["ear"]
    mar = measures["mar"]
    eyes_closed = ear < EAR_THRESHOLD
    yawning = mar > MAR_THRESHOLD

    if (eyes_closed and ear < EAR_HIGH) or (eyes_closed and yawning):
        risk = "HIGH"
    elif eyes_closed or yawning:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    # Confianza aproximada: qué tan lejos está el EAR del umbral
    margin = abs(ear - EAR_THRESHOLD) / EAR_THRESHOLD
    confidence = round(min(0.99, 0.5 + margin), 2)

    return {
        "alert": eyes_closed or yawning,
        "face_detected": True,
        "eye_state": "closed" if eyes_closed else "open",
        "ear_ratio": round(ear, 3),
        "mar_ratio": round(mar, 3),
        "yawning": yawning,
        "risk_level": risk,
        "confidence": confidence,
    }