
from typing import Literal, Optional

from pydantic import BaseModel, Field


class FatigueResult(BaseModel):
    alert: bool = Field(description="True si hay ojos cerrados o bostezo")
    face_detected: bool = Field(description="False si no se encontró rostro")
    eye_state: Literal["open", "closed", "unknown"]
    ear_ratio: Optional[float] = Field(
        default=None,
        description="Relación de aspecto ocular (EAR)"
    )
    mar_ratio: Optional[float] = Field(
        default=None,
        description="Relación de apertura de boca (MAR)"
    )
    yawning: bool
    risk_level: Literal["LOW", "MEDIUM", "HIGH", "UNKNOWN"]
    confidence: float = Field(ge=0, le=1)


class ErrorResponse(BaseModel):
    detail: str


class FatigueHistoryResponse(BaseModel):
    total: int
    events: list[FatigueResult]
