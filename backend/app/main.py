#creacion de  ruta pra que saber que la pi esta funcionando correctamente
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="API Detector de Somnolencia y Fatiga",
    description="Backend para detectar fatiga en conductores a partir de imágenes.",
    version="0.1.0",
)

# Por ahora permite todos los orígenes; luego se cambia por el dominio de Vercel
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ruta principal
@app.get("/", tags=["Sistema"])
def inicio():
    return {
        "mensaje": "API Detector de Somnolencia y Fatiga",
        "status": "Funcionando correctamente",
        "docs": "/docs",
        "health": "/health"
    }

# Ruta para comprobar el estado de la API
@app.get("/health", tags=["Sistema"], summary="Healthcheck")
def health():
    return {"status": "ok"}
