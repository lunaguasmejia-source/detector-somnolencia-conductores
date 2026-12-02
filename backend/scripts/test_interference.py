import json
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_DIR))

from app.ai.fatigue_detector import analyze_image_bytes  # noqa: E402
from app.ai.model_loader import load_face_landmarker  # noqa: E402

IMAGES_DIR = BACKEND_DIR / "tests" / "test_images"
EXTENSIONS = {".jpg", ".jpeg", ".png"}


def main():
    landmarker = load_face_landmarker()
    images = sorted(p for p in IMAGES_DIR.iterdir() if p.suffix.lower() in EXTENSIONS)

    if not images:
        print(f"No hay imágenes en {IMAGES_DIR}")
        return

    for path in images:
        result = analyze_image_bytes(landmarker, path.read_bytes())
        print(f"\n=== {path.name} ===")
        print(json.dumps(result, indent=2, ensure_ascii=False))

    landmarker.close()


if __name__ == "__main__":
    main()