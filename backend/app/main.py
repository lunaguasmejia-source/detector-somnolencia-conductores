
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.ai.model_loader import load_face_landmarker
from app.api.v1.fatigue import router as fatigue_router

logger = logging.getLogger("uvicorn.error")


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
    description="Backend para detectar fatiga en conductores a partir de imágenes.",
    version="0.2.0",
    lifespan=lifespan,
    telemetry={
        "tracing": False,
        "metrics": False,
        "logs": False,
    },
)

# Configuración CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registrar rutas de fatiga
app.include_router(fatigue_router)


@app.get("/health", tags=["Sistema"], summary="Healthcheck")
def health():
    return {
        "status": "ok",
        "model_loaded": app.state.landmarker is not None
    }
