# Uso de la API

URL base local: `http://127.0.0.1:8000`
Documentación interactiva: `/docs`

## POST /api/v1/fatigue/analyze

Envía un fotograma como `multipart/form-data` con el campo `file`.

```bash
curl -X POST "http://127.0.0.1:8000/api/v1/fatigue/analyze" \
  -F "file=@tests/test_images/ojos_cerrados_1.jpg;type=image/jpeg"
```

Respuesta (200):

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

Errores: 400 (vacío), 413 (más de 5 MB), 415 (formato), 422 (imagen dañada), 503 (modelo no disponible).

## GET /api/v1/fatigue/history

```bash
curl "http://127.0.0.1:8000/api/v1/fatigue/history"
```

## Ejemplo desde JavaScript (para el frontend)

```javascript
canvas.toBlob(async (blob) => {
  const form = new FormData();
  form.append("file", blob, "frame.jpg");
  const res = await fetch(`${API_URL}/api/v1/fatigue/analyze`, {
    method: "POST",
    body: form,
  });
  const data = await res.json();
  if (data.alert) { /* mostrar alerta roja y sonar alarma */ }
}, "image/jpeg", 0.8);
```