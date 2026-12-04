import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_DIR))

from app.ai.fatigue_detector import measure_face  # noqa: E402
from app.ai.image_processing import bytes_to_rgb_array  # noqa: E402
from app.ai.model_loader import load_face_landmarker  # noqa: E402
from app.ai.postprocessing import EAR_THRESHOLD, MAR_THRESHOLD  # noqa: E402

IMAGES_DIR = BACKEND_DIR / "tests" / "test_images"
EXTENSIONS = {".jpg", ".jpeg", ".png"}


def main():
    landmarker = load_face_landmarker()
    print(f"Umbrales actuales: EAR < {EAR_THRESHOLD}  |  MAR > {MAR_THRESHOLD}\n")
    print(f"{'Foto':32} {'EAR':>7} {'MAR':>7}")
    print("-" * 48)

    for path in sorted(p for p in IMAGES_DIR.iterdir() if p.suffix.lower() in EXTENSIONS):
        m = measure_face(landmarker, bytes_to_rgb_array(path.read_bytes()))
        if m["face_detected"]:
            print(f"{path.name:32} {m['ear']:7.3f} {m['mar']:7.3f}")
        else:
            print(f"{path.name:32} {'sin rostro':>15}")

    landmarker.close()


if __name__ == "__main__":
    main()