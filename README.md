# 😴🚗 Detector de Somnolencia y Fatiga en Conductores

> Aplicación web que **vigila el rostro del conductor con la cámara** y lanza una **alerta roja 🔴 y una alarma sonora 🔔** cuando detecta ojos cerrados o bostezos.

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?logo=django&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-0097A7?logo=google&logoColor=white)
![Render](https://img.shields.io/badge/Backend-Render-46E3B7?logo=render&logoColor=white)
![Vercel](https://img.shields.io/badge/Frontend-Vercel-000000?logo=vercel&logoColor=white)

---

## 📌 Tabla de contenido

1. [Problema que resuelve](#-problema-que-resuelve)
2. [Integrantes y roles](#-integrantes-y-roles)
3. [Enlaces desplegados](#-enlaces-desplegados)
4. [Arquitectura](#-arquitectura)
5. [Tecnologías](#-tecnologías)
6. [Cómo funciona la detección](#-cómo-funciona-la-detección)
7. [Endpoints de la API](#-endpoints-de-la-api)
8. [Estructura del repositorio](#-estructura-del-repositorio)
9. [Ejecución en local](#-ejecución-en-local)
10. [Variables de entorno](#-variables-de-entorno)
11. [Despliegue](#-despliegue)
12. [Pruebas](#-pruebas)
13. [Hitos de desarrollo (commits)](#-hitos-de-desarrollo-commits)
14. [Limitaciones y mejoras futuras](#-limitaciones-y-mejoras-futuras)

---

## 🎯 Problema que resuelve

Los **siniestros viales** causados por **microsueños y fatiga ocular** son una de las principales causas de accidentes en conductores de **transporte de carga 🚛, pasajeros 🚌 y turnos nocturnos 🌙**.

Este proyecto analiza el rostro del conductor en tiempo casi real y avisa **antes** de que el cansancio provoque un accidente.

---

## 👩‍💻 Integrantes y roles

| 👤 Integrante | 🎭 Rol | 🛠️ Responsabilidad principal |
|---|---|---|
| **Luna Aguas Mejía** | 👑 Líder del proyecto | Coordinación, repositorio, integración de ramas y control de commits |
| **Alejandra Londoño** | 🏗️ Arquitecta, Backend y FastAPI | Servidor FastAPI, CORS, Swagger y despliegue en Render |
| **María Paula Rivera** | 🧠 Especialista en IA y visión artificial | Modelo preentrenado, cálculo de EAR/MAR y calibración |
| **Isabella Zambrano** | 🎨 Desarrolladora Frontend Django | Proyecto Django, plantillas y despliegue en Vercel |
| **Angie Rodríguez** | 📸 Especialista en interfaz de cámara y UX | Cámara web, envío de fotogramas, alerta y alarma |

---

## 🌐 Enlaces desplegados

| 🔗 Servicio | 📍 Enlace |
|---|---|
| 🖥️ **Frontend (Django en Vercel)** | https://detector-somnolencia-conductores-gamma.vercel.app/ |
| ⚙️ **Backend (FastAPI en Render)** | https://detector-somnolencia-conductores-1.onrender.com |
| 📚 **Documentación Swagger** | https://detector-somnolencia-conductores-1.onrender.com/docs |
| ❤️ **Healthcheck** | https://detector-somnolencia-conductores-1.onrender.com/health |

> ⏳ **Nota:** el backend está en el plan gratuito de Render. Si lleva un rato sin usarse, **se duerme** y la primera petición puede tardar hasta un minuto en responder.

---

## 🏛️ Arquitectura

```
   👤 Conductor
        │
        ▼
┌───────────────────────────┐
│  🖥️ FRONTEND  (Django)     │   Vercel
│  • Cámara web (getUserMedia)│
│  • Captura 1 fotograma/seg │
│  • Alerta roja + alarma    │
└─────────────┬─────────────┘
              │  📤 POST /api/v1/fatigue/analyze  (imagen JPG)
              ▼
┌───────────────────────────┐
│  ⚙️ BACKEND  (FastAPI)     │   Render
│  • Valida la imagen        │
│  • 🧠 MediaPipe Face       │
│    Landmarker              │
│  • Calcula EAR y MAR       │
│  • Clasifica el riesgo     │
└─────────────┬─────────────┘
              │  📥 JSON con el resultado
              ▼
   🔴 Alerta visual + 🔔 alarma sonora
```

---

## 🧰 Tecnologías

| Capa | Tecnología | Para qué se usa |
|---|---|---|
| 🖥️ Frontend | **Django** + HTML5 + Bootstrap 5 | Página y plantillas |
| 📷 Cámara | **JavaScript** (`getUserMedia`, `<canvas>`, `fetch`) | Capturar y enviar fotogramas |
| ⚙️ Backend | **FastAPI** + **Uvicorn** | API REST |
| ✅ Validación | **Pydantic** | Esquemas de entrada y salida |
| 🧠 IA | **MediaPipe Face Landmarker** | Detección de 478 puntos del rostro (modelo preentrenado) |
| 🖼️ Imágenes | **Pillow** + **NumPy** | Preprocesamiento |
| 🧪 Pruebas | **pytest** + **httpx** | Pruebas automáticas de la API |
| 🚀 Despliegue | **Render** y **Vercel** | Backend y frontend en la nube |
| 🔀 Versionado | **Git** + **GitHub** | Monorepo con `/frontend` y `/backend` |

---

## 🔍 Cómo funciona la detección

1. 📸 La cámara captura **un fotograma cada segundo**.
2. 🧠 **MediaPipe** ubica los puntos del rostro (ojos y boca).
3. 👁️ Se calcula el **EAR** (*Eye Aspect Ratio*, relación de aspecto ocular):

   ```
   EAR = ( |p2 − p6| + |p3 − p5| ) / ( 2 · |p1 − p4| )
   ```
   Un EAR **alto** significa ojo abierto; un EAR **bajo** significa ojo cerrado.
4. 👄 Se calcula el **MAR** (*Mouth Aspect Ratio*): apertura vertical de los labios sobre el ancho de la boca. Un MAR **alto** indica un **bostezo**.
5. 🚦 Se clasifica el riesgo:

   | Nivel | Condición |
   |---|---|
   | 🟢 `LOW` | Ojos abiertos y sin bostezo |
   | 🟡 `MEDIUM` | Ojos cerrados **o** bostezo |
   | 🔴 `HIGH` | Cierre muy marcado, o ojos cerrados y bostezo a la vez |
   | ⚪ `UNKNOWN` | No se detectó rostro |

6. ⏱️ En el frontend, para **no confundir un parpadeo con un microsueño**, la alerta roja se activa con **2 fotogramas consecutivos con ojos cerrados** o con **un bostezo**.

> 🎚️ Los umbrales iniciales son `EAR < 0.21` (ojos cerrados) y `MAR > 0.6` (bostezo). Se calibraron con fotos reales; el detalle está en [`backend/docs/modelo_ia.md`](backend/docs/modelo_ia.md).
>
> ⚡ El análisis de una imagen tarda alrededor de **15 ms** en CPU (medido en local, sin contar la red).

---

## 📡 Endpoints de la API

Documentación interactiva: **`/docs`** (Swagger).

| Método | Ruta | Descripción |
|---|---|---|
| `GET` | `/health` | ❤️ Estado del servicio y del modelo |
| `POST` | `/api/v1/fatigue/analyze` | 📤 Recibe un fotograma y devuelve el análisis de fatiga |
| `GET` | `/api/v1/fatigue/history` | 🕘 Eventos de fatiga detectados en la sesión activa |

### 📤 `POST /api/v1/fatigue/analyze`

Se envía como `multipart/form-data` con el campo `file` (JPG, PNG o WEBP, máx. 5 MB).

```bash
curl -X POST "https://detector-somnolencia-conductores-1.onrender.com/api/v1/fatigue/analyze" \
  -F "file=@foto.jpg;type=image/jpeg"
```

Respuesta `200`:

```json
{
  "alert": true,
  "face_detected": true,
  "eye_state": "closed",
  "ear_ratio": 0.16,
  "mar_ratio": 0.12,
  "yawning": false,
  "risk_level": "HIGH",
  "confidence": 0.94
}
```

### 🕘 `GET /api/v1/fatigue/history`

```json
{
  "total": 1,
  "events": [
    {
      "timestamp": "2026-12-03T15:30:00Z",
      "eye_state": "closed",
      "ear_ratio": 0.16,
      "mar_ratio": 0.12,
      "yawning": false,
      "risk_level": "HIGH",
      "confidence": 0.94
    }
  ]
}
```

### 🚨 Códigos de error

| Código | Cuándo ocurre |
|---|---|
| `400` | La imagen llegó vacía |
| `413` | La imagen pesa más de 5 MB |
| `415` | El archivo no es JPG, PNG o WEBP |
| `422` | No se envió archivo, o la imagen está dañada |
| `503` | El modelo de IA no está cargado |
| `500` | Error interno inesperado |

---

## 🗂️ Estructura del repositorio

```
detector-somnolencia-conductores/
├── 📁 backend/
│   ├── app/
│   │   ├── ai/                  🧠 modelo, preprocesamiento, EAR/MAR, riesgo
│   │   ├── api/v1/fatigue.py    📡 endpoints REST
│   │   ├── services/            🕘 historial y validación de imágenes
│   │   ├── schemas.py           ✅ modelos Pydantic
│   │   └── main.py              ⚙️ app FastAPI, CORS y healthcheck
│   ├── scripts/                 🧰 descarga del modelo, pruebas y calibración
│   ├── tests/                   🧪 pruebas automáticas y fotos de prueba
│   ├── docs/                    📚 documentación del backend
│   ├── requirements.txt
│   └── .env.example
├── 📁 frontend/
│   ├── config/                  ⚙️ configuración de Django
│   ├── core/
│   │   ├── templates/core/      🎨 plantilla HTML
│   │   ├── static/core/         📸 JavaScript de la cámara y estilos
│   │   └── views.py
│   ├── manage.py
│   ├── requirements.txt
│   └── vercel.json
├── .gitignore
└── README.md
```

---

## 💻 Ejecución en local

### 📋 Requisitos

- 🐍 Python 3.10 a 3.12 (recomendado 3.11)
- 🔀 Git
- 📷 Una cámara web y un navegador moderno

### 1️⃣ Clonar el repositorio

```bash
git clone https://github.com/lunaguasmejia-source/detector-somnolencia-conductores.git
cd detector-somnolencia-conductores
```

### 2️⃣ Backend ⚙️

```bash
cd backend
python -m venv venv
```

Activar el entorno virtual:

| Sistema | Comando |
|---|---|
| 🪟 Windows (PowerShell) | `.\venv\Scripts\Activate.ps1` |
| 🐧 Linux / 🍎 Mac | `source venv/bin/activate` |

```bash
pip install -r requirements.txt
python scripts/download_model.py     # descarga face_landmarker.task
uvicorn app.main:app --reload
```

- 🌐 API: http://127.0.0.1:8000
- 📚 Swagger: http://127.0.0.1:8000/docs

### 3️⃣ Frontend 🖥️

En **otra terminal**:

```bash
cd frontend
python -m venv venv
```

Activar el entorno virtual (igual que arriba) y luego:

```bash
pip install -r requirements.txt
```

Definir a qué backend se conecta y arrancar:

| Sistema | Comandos |
|---|---|
| 🪟 PowerShell | `$env:API_URL = "http://127.0.0.1:8000"` y luego `python manage.py runserver 8001` |
| 🐧 Linux / 🍎 Mac | `API_URL=http://127.0.0.1:8000 python manage.py runserver 8001` |

Abrir 👉 **http://127.0.0.1:8001**, pulsar **Iniciar monitoreo** ▶️ y aceptar el permiso de la cámara.

> 💡 Para probar el frontend contra el backend ya desplegado, usa `API_URL=https://detector-somnolencia-conductores-1.onrender.com`.

---

## 🔐 Variables de entorno

### ⚙️ Backend (Render)

| Variable | Descripción | Ejemplo |
|---|---|---|
| `ALLOWED_ORIGINS` | Dominios permitidos por CORS, separados por coma, sin barra final | `https://mi-app.vercel.app` |
| `PYTHON_VERSION` | Versión de Python en Render | `3.11.9` |

### 🖥️ Frontend (Vercel)

| Variable | Descripción | Ejemplo |
|---|---|---|
| `API_URL` | URL del backend, sin barra final | `https://detector-somnolencia-conductores-1.onrender.com` |
| `SECRET_KEY` | Clave secreta de Django | *(cadena larga aleatoria)* |
| `DEBUG` | Modo depuración | `False` |

> 🔒 Los archivos `.env` **no se suben** al repositorio. El de ejemplo es `backend/.env.example`.

---

## 🚀 Despliegue

### ⚙️ Backend en Render

| Campo | Valor |
|---|---|
| Root Directory | `backend` |
| Build Command | `pip install -r requirements.txt && python scripts/download_model.py` |
| Start Command | `uvicorn app.main:app --host 0.0.0.0 --port $PORT` |
| Health Check Path | `/health` |

🧠 El archivo del modelo **no está en el repositorio**: se descarga durante el *build* para evitar *timeouts* al iniciar.

### 🖥️ Frontend en Vercel

| Campo | Valor |
|---|---|
| Root Directory | `frontend` |
| Framework Preset | Other |
| Configuración | `vercel.json` + `config/wsgi.py` (`app = application`) |

🔗 **CORS:** el backend solo acepta peticiones del dominio del frontend, definido en `ALLOWED_ORIGINS`.

---

## 🧪 Pruebas

Pruebas automáticas de la API (desde `backend/`, con el modelo descargado):

```bash
python -m pytest tests/test_api.py -v
```

Verifican el healthcheck, los errores `400`, `415` y `422`, el análisis con una foto real y el historial.

Otros scripts útiles 🧰:

| Script | Para qué sirve |
|---|---|
| `scripts/test_inference.py` | Analiza las fotos de `tests/test_images/` e imprime el resultado |
| `scripts/calibrate.py` | Muestra el EAR y el MAR de cada foto para ajustar los umbrales |
| `scripts/download_model.py` | Descarga el modelo preentrenado |

---

## 🏁 Hitos de desarrollo (commits)

El repositorio tiene **exactamente 4 commits hito**:

| # | 📝 Commit | 📅 Entrega |
|---|---|---|
| 1️⃣ | `feat(setup): estructura base del proyecto django y fastapi con configuracion de despliegue` | 1 de diciembre |
| 2️⃣ | `feat(ai-core): integracion de modelo preentrenado y logica de procesamiento de imagen` | 2 de diciembre |
| 3️⃣ | `feat(api): implementacion de endpoints rest y documentacion detallada en swagger` | 3 de diciembre |
| 4️⃣ | `feat(ui-cam): interfaz grafica en django con captura de camara web y consumo de api` | 4 de diciembre |

🔀 **Flujo de trabajo:** cada integrante desarrolló su parte en una **rama propia** y la líder integró los archivos en `main`, para mantener un historial limpio de 4 commits. Las ramas se conservan en el repositorio como evidencia del trabajo individual.

---

## ⚠️ Limitaciones y mejoras futuras

**Limitaciones actuales**

- 🌑 Poca luz, gafas oscuras o el rostro de lado reducen la precisión.
- 🎚️ Los umbrales de EAR y MAR pueden variar entre personas y cámaras.
- 😴 El plan gratuito de Render se duerme tras un tiempo sin uso.
- 🧠 El historial se guarda en memoria: se reinicia cuando el servidor se reinicia.

**Ideas a futuro**

- 🔧 Calibración automática por conductor.
- 🌙 Soporte de cámaras infrarrojas para conducción nocturna.
- 💾 Historial persistente en base de datos.
- 📱 Versión móvil y notificaciones a una central de monitoreo.

---

## 🎤 Exposición

📅 **7 de diciembre** · ⏱️ máximo 20 minutos · 🏫 presencial.

<p align="center">Hecho con 💙 por el equipo del Proyecto 1 · Tecnología en Análisis y Desarrollo de Software</p>