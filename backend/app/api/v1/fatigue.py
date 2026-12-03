from fastapi import APIRouter, File, HTTPException, Request, UploadFile

from app.ai.fatigue_detector import analyze_image_bytes
from app.schemas import ErrorResponse, FatigueHistoryResponse, FatigueResult
from app.services.history import history_store
from app.services.validation import ImageValidationError, validate_image

router = APIRouter(prefix="/api/v1/fatigue", tags=["Fatiga"])


@router.post(
    "/analyze",
    response_model=FatigueResult,
    summary="Analizar un fotograma del conductor",
    description=(
        "Recibe una imagen del rostro del conductor y devuelve si hay señales de fatiga: "
        "ojos cerrados (según el EAR) o bostezo (según el MAR). "
        "Si hay alerta, el evento se guarda en el historial de la sesión."
    ),
    responses={
        400: {"model": ErrorResponse, "description": "El archivo está vacío"},
        413: {"model": ErrorResponse, "description": "La imagen supera 5 MB"},
        415: {"model": ErrorResponse, "description": "Formato de imagen no soportado"},
        422: {"model": ErrorResponse, "description": "Imagen dañada o archivo no enviado"},
        503: {"model": ErrorResponse, "description": "El modelo de IA no está disponible"},
    },
)
async def analyze(
    request: Request,
    file: UploadFile = File(..., description="Fotograma en JPG, PNG o WEBP (máx. 5 MB)"),
):
    data = await file.read()

    try:
        validate_image(file.content_type, data)
    except ImageValidationError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.message)

    landmarker = request.app.state.landmarker
    if landmarker is None:
        raise HTTPException(
            status_code=503,
            detail="El modelo de IA no está disponible. Intenta más tarde.",
        )

    try:
        result = analyze_image_bytes(landmarker, data)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))

    if result["alert"]:
        history_store.add(result)

    return result


@router.get(
    "/history",
    response_model=FatigueHistoryResponse,
    summary="Historial de eventos de fatiga",
    description=(
        "Devuelve los eventos de fatiga detectados durante la sesión activa "
        "(máximo 100, se reinicia cuando el servidor se reinicia)."
    ),
)
def history():
    events = history_store.list()
    return {"total": len(events), "events": events}