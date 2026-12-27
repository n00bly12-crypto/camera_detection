"""Live Windows preview. All paths are relative to this file."""
import argparse
import os
from pathlib import Path
from time import monotonic, sleep

import cv2
import numpy as np
from camera_sources import select_camera

ROOT = Path(__file__).resolve().parent
ROAD_CLASSES = [0, 1, 2, 3, 5, 7, 9, 11]
MODES = ("combined", "objects", "lanes", "canny")
os.environ.setdefault("YOLO_OFFLINE", "true")


def load_model(filename):
    path = ROOT / "models" / filename
    if not path.is_file():
        raise SystemExit(f"Missing model: {path}. Extract the full ZIP first.")
    print(f"Loading {path.name}...")
    from ultralytics import YOLO
    return YOLO(str(path))


class Detection:
    def __init__(self, mode):
        self.lanes = load_model("lane_best_150.pt") if mode in ("combined", "lanes") else None
        self.objects = load_model("yolo11n.pt") if mode in ("combined", "objects") else None

    def process(self, frame, mode):
        if mode == "canny":
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            return cv2.cvtColor(cv2.Canny(gray, 80, 160), cv2.COLOR_GRAY2BGR)
        annotated = frame.copy()
        if mode in ("combined", "lanes"):
            lanes = self.lanes.predict(frame, conf=0.25, verbose=False)[0]
            annotated = lanes.plot()
        if mode in ("combined", "objects"):
            classes = ROAD_CLASSES if mode == "combined" else None
            objects = self.objects.predict(frame, conf=0.45, classes=classes, verbose=False)[0]
            annotated = objects.plot(img=annotated)
        return annotated


def test_images(mode):
    # Exercise the same pipeline as live mode without touching the webcam.
    sample = np.fromfile(ROOT / "road_test.jpg", dtype=np.uint8)
    frame = cv2.imdecode(sample, cv2.IMREAD_COLOR)
    if frame is None:
        raise SystemExit("Could not read road_test.jpg")
    out = ROOT / "test_results"
    out.mkdir(exist_ok=True)
    pipeline = Detection("combined" if mode == "test" else mode)
    for name in MODES if mode == "test" else (mode,):
        image = pipeline.process(frame, name)
        ok, data = cv2.imencode(".png", image)
        if not ok:
            raise SystemExit("Failed to encode preview")
        data.tofile(out / f"{name}.png")
        print(f"Saved {name}.png")
    print(f"Test complete: {out}")


def live(mode, index):
    pipeline = Detection(mode)
    title = f"Camera Detection - {mode}"
    print(f"Opening camera {index}. Press Q or Esc in the preview to stop.")
    cap = cv2.VideoCapture(index, cv2.CAP_DSHOW)
    try:
        if not cap.isOpened():
            raise SystemExit("Camera unavailable. Check the connection and close other camera apps.")
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        last_frame = monotonic()
        cv2.namedWindow(title, cv2.WINDOW_NORMAL)
        while True:
            ok, frame = cap.read()
            if ok:
                image = pipeline.process(frame, mode)
                now = monotonic()
                fps = 1 / max(now - last_frame, 0.0001)
                last_frame = now
                cv2.putText(image, f"FPS: {fps:.1f}", (10, 30),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.75, (255, 255, 255), 2)
                cv2.imshow(title, image)
            elif monotonic() - last_frame > 5:
                raise SystemExit("Camera stopped delivering frames. Check the connection.")
            else:
                sleep(0.03)
            if cv2.waitKey(1) & 255 in (27, ord("q"), ord("Q")):
                break
            if cv2.getWindowProperty(title, cv2.WND_PROP_VISIBLE) < 1:
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", nargs="?", choices=(*MODES, "test"), default="combined")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--camera", type=int)
    source.add_argument("--source", choices=("laptop", "external"))
    parser.add_argument("--test", action="store_true", help="Use road_test.jpg instead of a webcam")
    args = parser.parse_args()
    if args.mode == "test" or args.test:
        test_images(args.mode)
    else:
        index = select_camera(args.source) if args.source else args.camera
        live(args.mode, index if index is not None else int(os.getenv("CAMERA_INDEX", "0")))
