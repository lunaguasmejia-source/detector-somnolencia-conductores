import urllib.request
from pathlib import Path

MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/"
    "face_landmarker/face_landmarker/float16/1/face_landmarker.task"
)
DEST = Path(__file__).resolve().parents[1] / "models" / "face_landmarker.task"


def main():
    DEST.parent.mkdir(parents=True, exist_ok=True)
    if DEST.exists():
        print(f"El modelo ya existe en {DEST}")
        return
    print("Descargando modelo...")
    urllib.request.urlretrieve(MODEL_URL, DEST)
    print(f"Modelo guardado en {DEST}")


if __name__ == "__main__":
    main()