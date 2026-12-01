# Detector de Somnolencia y Fatiga en Conductores

Aplicación web que monitorea el rostro de un conductor a través de la cámara y detecta señales de fatiga (ojos cerrados de forma consecutiva y bostezos). Cuando identifica riesgo, la interfaz activa una alerta visual roja y una alarma sonora en el navegador.

**Problema que resuelve:** los siniestros viales causados por microsueños y fatiga ocular en conductores de transporte de carga, pasajeros o turnos nocturnos.

## Integrantes y roles

| Integrante | Rol |
|---|---|
| Luna Aguas Mejía | Líder del proyecto |
| Alejandra Londoño | Arquitecta, Backend y FastAPI |
| María Paula Rivera | Especialista en IA y visión artificial |
| Isabella Zambrano | Desarrolladora Frontend Django |
| Angie Rodríguez | Especialista en interfaz de cámara y UX |

## Enlaces del proyecto

| Servicio | Enlace |
|---|---|
| Backend (FastAPI en Render) | _pendiente_ |
| Documentación Swagger (`/docs`) | _pendiente_ |
| Frontend (Django en Vercel) | _pendiente_ |

## Arquitectura

```
Navegador (cámara web)
        │  captura un fotograma cada 1 segundo
        ▼
Frontend Django (Vercel)
        │  envía la imagen por HTTP (fetch)
        ▼
Backend FastAPI (Render)
        │  modelo preentrenado + cálculo del EAR
        ▼
Respuesta JSON  →  alerta visual roja y alarma sonora
```

### Tecnologías

- **Frontend:** Django, HTML5, CSS, JavaScript (`getUserMedia`, `<canvas>`), desplegado en Vercel.
- **Backend:** Python, FastAPI, Uvicorn, Pydantic, desplegado en Render.
- **IA / visión artificial:** MediaPipe Face Landmarker (`face_landmarker.task`), OpenCV y Pillow. Inferencia en CPU.
- **Control de versiones:** Git y GitHub (monorepo con las carpetas `/frontend` y `/backend`).

## Endpoints de la API

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/health` | Verifica que el servicio esté activo. |
| POST | `/api/v1/fatigue/analyze` | Recibe un fotograma y devuelve el estado de alerta, el EAR y el nivel de riesgo. |
| GET | `/api/v1/fatigue/history` | Devuelve el registro de eventos de fatiga detectados en la sesión activa. |

Ejemplo de respuesta de `POST /api/v1/fatigue/analyze`:

```json
{
  "alert": true,
  "eye_state": "closed",
  "ear_ratio": 0.16,
  "risk_level": "HIGH",
  "confidence": 0.94
}
```

> El **EAR** (Eye Aspect Ratio) es la relación de aspecto ocular: un valor bajo indica que los ojos están cerrados.

## Estructura del repositorio

```
.
├── backend/
│   ├── app/
│   │   └── main.py
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── config/
│   ├── manage.py
│   ├── requirements.txt
│   └── vercel.json
├── .gitignore
└── README.md
```

## Ejecución en local

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate          # Windows (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
uvicorn app.main:app --reload
```

- API: http://127.0.0.1:8000
- Swagger: http://127.0.0.1:8000/docs

### Frontend

```bash
cd frontend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
```

- Aplicación: http://127.0.0.1:8000 (si el backend ya usa ese puerto, ejecutar `python manage.py runserver 8001`).

## Variables de entorno

Se usa un archivo `.env` local (no se sube al repositorio). El archivo `backend/.env.example` muestra las variables necesarias.

| Variable | Descripción |
|---|---|
| `ALLOWED_ORIGINS` | Dominios permitidos por CORS (el dominio del frontend en Vercel). |

## Hitos de desarrollo (commits)

| # | Commit | Entrega |
|---|---|---|
| 1 | `feat(setup): estructura base del proyecto django y fastapi con configuracion de despliegue` | 1 de diciembre |
| 2 | `feat(ai-core): integracion de modelo preentrenado y logica de procesamiento de imagen` | 2 de diciembre |
| 3 | `feat(api): implementacion de endpoints rest y documentacion detallada en swagger` | 3 de diciembre |
| 4 | `feat(ui-cam): interfaz grafica en django con captura de camara web y consumo de api` | 4 de diciembre |

## Exposición

Exposición presencial del proceso de desarrollo (máximo 20 minutos): **7 de diciembre**.