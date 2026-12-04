
FROM python:3.11-slim

WORKDIR /app

# Dependencias del sistema para MediaPipe
RUN apt-get update && apt-get install -y \
    libgles2 \
    libegl1 \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Dependencias de Python
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Código de la aplicación
COPY . .

# Iniciar FastAPI
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-10000}"]
