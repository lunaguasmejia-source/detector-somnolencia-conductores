
from typing import Literal, Optional

from pydantic import BaseModel, Field


class FatigueResult(BaseModel):
    alert: bool
    face_detected: bool
    eye_state: Literal["open", "closed", "unknown"]
    ear_ratio: Optional[float] = None
    mar_ratio: Optional[float] = None
    yawning: bool
    risk_level: Literal["LOW", "MEDIUM", "HIGH", "UNKNOWN"]
    confidence: float = Field(ge=0, le=1)


class ErrorResponse(BaseModel):
    detail: str


class FatigueHistoryEvent(FatigueResult):
    timestamp: str


class FatigueHistoryResponse(BaseModel):
    total: int
    events: list[FatigueHistoryEvent]
