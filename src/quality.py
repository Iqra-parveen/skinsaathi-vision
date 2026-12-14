"""Photo quality check (blur, dark, bright) and face detection (YuNet)."""
import threading

import cv2
import numpy as np

from src import config

BLUR_THR = 80.0
DARK_THR = 45
BRIGHT_THR = 200

FACE_MODEL = config.MODELS_DIR / "face_detection_yunet_2023mar.onnx"
FACE_SCORE = 0.9           # the detector must be at least 90% sure it is a face
MIN_FACE_FRACTION = 0.05   # the face box must cover at least 5% of the photo

_detector = None
_lock = threading.Lock()   # the app can serve several users at once


def _gray(img_rgb):
    h, w = img_rgb.shape[:2]
    k = 480 / max(h, w)                      # fixed size, so blur is comparable
    small = cv2.resize(img_rgb, (max(1, int(w * k)), max(1, int(h * k))))
    return cv2.cvtColor(small, cv2.COLOR_RGB2GRAY)


def check_quality(img_rgb, blur_thr=BLUR_THR, dark_thr=DARK_THR,
                  bright_thr=BRIGHT_THR):
    """Return (problems, measurements). Empty problems list = photo is fine."""
    gray = _gray(img_rgb)
    blur = float(cv2.Laplacian(gray, cv2.CV_64F).var())
    mean = float(gray.mean())
    problems = []
    if blur < blur_thr:
        problems.append("blurry")
    if mean < dark_thr:
        problems.append("too dark")
    if mean > bright_thr:
        problems.append("too bright")
    return problems, {"blur": round(blur, 1), "brightness": round(mean, 1)}


def _get_detector():
    global _detector
    if _detector is None:
        if not FACE_MODEL.exists():
            raise FileNotFoundError(f"Face model not found: {FACE_MODEL}")
        _detector = cv2.FaceDetectorYN.create(
            str(FACE_MODEL), "", (320, 320), FACE_SCORE, 0.3, 5000)
    return _detector


def has_face(img_rgb):
    """True only if a face is found with high confidence and is big enough."""
    h, w = img_rgb.shape[:2]
    k = min(1.0, 640 / max(h, w))
    small = cv2.resize(img_rgb, (max(1, int(w * k)), max(1, int(h * k))))
    bgr = cv2.cvtColor(small, cv2.COLOR_RGB2BGR)
    sh, sw = bgr.shape[:2]
    with _lock:
        detector = _get_detector()
        detector.setInputSize((sw, sh))
        _, faces = detector.detect(bgr)
    if faces is None:
        return False
    return any(float(f[2]) * float(f[3]) >= MIN_FACE_FRACTION * sw * sh for f in faces)