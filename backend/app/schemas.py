from typing import Literal, Optional

from pydantic import BaseModel, Field


class FatigueResult(BaseModel):
    alert: bool = Field(description="True si hay ojos cerrados o bostezo")
    face_detected: bool = Field(description="False si no se encontró rostro")
    eye_state: Literal["open", "closed", "unknown"]
    ear_ratio: Optional[float] = Field(description="Relación de aspecto ocular (EAR)")
    mar_ratio: Optional[float] = Field(description="Relación de apertura de boca (MAR)")
    yawning: bool
    risk_level: Literal["LOW", "MEDIUM", "HIGH", "UNKNOWN"]
    confidence: float = Field(ge=0, le=1)

    model_config = {
        "json_schema_extra": {
            "example": {
                "alert": True,
                "face_detected": True,
                "eye_state": "closed",
                "ear_ratio": 0.16,
                "mar_ratio": 0.12,
                "yawning": False,
                "risk_level": "HIGH",
                "confidence": 0.94,
            }
        }
    }