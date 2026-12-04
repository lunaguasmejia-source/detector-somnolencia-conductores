# Modelo de IA

## Modelo
MediaPipe Face Landmarker (Google), preentrenado. Detecta el rostro y ubica 478 puntos.
Corre en CPU, sin GPU.

## Métricas
- **EAR (Eye Aspect Ratio):** (|p2-p6| + |p3-p5|) / (2·|p1-p4|) por ojo, promediando ambos.
  Baja cuando el ojo se cierra.
- **MAR (Mouth Aspect Ratio):** apertura vertical de los labios interiores sobre el ancho de la boca.
  Sube cuando se bosteza.

## Umbrales calibrados
Foto                                 EAR     MAR
------------------------------------------------
bostezo.jpeg                       0.018   0.901
cabeza_girada.jpeg                 1.061   0.240
ojos_abiertos.jpeg                 0.282   0.002
ojos_cerrados.jpeg                 0.049   0.006
sin_rostro.jpeg                       sin rostro

Umbral de ojos cerrados: EAR < ___  |  Umbral de bostezo: MAR > ___

## Rendimiento
Tiempo medio de análisis por imagen: ___ ms (CPU).

## Limitaciones
- Poca luz, gafas oscuras o el rostro de lado reducen la precisión.
- Los umbrales varían entre personas y cámaras.
- Un parpadeo normal se filtra exigiendo 2 fotogramas seguidos con ojos cerrados (en el frontend).