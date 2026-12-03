import logging
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.ai.model_loader import load_face_landmarker
from app.api.v1 import fatigue

logger = logging.getLogger("uvicorn.error")

# En Render se define ALLOWED_ORIGINS con el dominio de Vercel
ALLOWED_ORIGINS = [
    o.strip() for o in os.getenv("ALLOWED_ORIGINS", "*").split(",") if o.strip()
]

tags_metadata = [
    {"name": "Sistema", "description": "Estado del servicio."},
    {"name": "Fatiga", "description": "Análisis de somnolencia y fatiga en conductores."},
]


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        app.state.landmarker = load_face_landmarker()
        logger.info("Modelo Face Landmarker cargado correctamente")
    except FileNotFoundError as exc:
        app.state.landmarker = None
        logger.error(str(exc))
    yield
    if app.state.landmarker is not None:
        app.state.landmarker.close()


app = FastAPI(
    title="API Detector de Somnolencia y Fatiga",
    description=(
        "Backend que analiza fotogramas del rostro de un conductor y detecta "
        "ojos cerrados y bostezos usando MediaPipe Face Landmarker."
    ),
    version="0.3.0",
    openapi_tags=tags_metadata,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(fatigue.router)


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    logger.exception("Error no controlado")
    return JSONResponse(status_code=500, content={"detail": "Error interno del servidor"})


@app.get("/health", tags=["Sistema"], summary="Healthcheck")
def health():
    return {"status": "ok", "model_loaded": app.state.landmarker is not None}