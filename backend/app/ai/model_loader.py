from pathlib import Path

from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision

# backend/models/face_landmarker.task
MODEL_PATH = Path(__file__).resolve().parents[2] / "models" / "face_landmarker.task"


def load_face_landmarker(model_path: Path = MODEL_PATH):
    """Carga el modelo MediaPipe Face Landmarker. Debe llamarse una sola vez."""
    if not Path(model_path).exists():
        raise FileNotFoundError(
            f"No se encontró el modelo en {model_path}. "
            "Ejecuta: python scripts/download_model.py"
        )
    options = vision.FaceLandmarkerOptions(
        base_options=mp_python.BaseOptions(model_asset_path=str(model_path)),
        running_mode=vision.RunningMode.IMAGE,
        num_faces=1,
    )
    return vision.FaceLandmarker.create_from_options(options)