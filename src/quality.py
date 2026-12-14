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
USE_GEOMETRY = True        # also check that eyes, nose and mouth sit like a real face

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


def plausible_geometry(face):
    """face: one YuNet row [x, y, w, h, 5 landmarks (x, y) x5, score]."""
    x, y, w, h = [float(v) for v in face[0:4]]
    lm = np.asarray(face[4:14], dtype=float).reshape(5, 2)
    right_eye, left_eye, nose, mouth_r, mouth_l = lm
    d = float(np.linalg.norm(left_eye - right_eye))
    if d < 1e-6 or w < 1 or h < 1:
        return False
    if not 0.25 <= d / w <= 0.80:
        return False
    u = (left_eye - right_eye) / d                      # along the eye line
    if abs(np.degrees(np.arctan2(u[1], u[0]))) > 35:    # head tilt
        return False
    v = np.array([-u[1], u[0]])                          # points down the face
    mid = (right_eye + left_eye) / 2
    mouth = (mouth_r + mouth_l) / 2
    n_u, n_v = np.dot(nose - mid, u), np.dot(nose - mid, v)
    m_u, m_v = np.dot(mouth - mid, u), np.dot(mouth - mid, v)
    mouth_w = float(np.linalg.norm(mouth_l - mouth_r))
    return bool(
        abs(n_u) <= 0.40 * d                 # nose is near the middle
        and 0.20 * d <= n_v <= 1.20 * d      # nose is below the eyes
        and m_v >= n_v + 0.10 * d            # mouth is below the nose
        and m_v <= 2.20 * d
        and abs(m_u) <= 0.55 * d             # mouth is near the middle
        and 0.35 * d <= mouth_w <= 1.50 * d
    )


def has_face(img_rgb):
    """True only for a confident, big, human-shaped face."""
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
    for f in faces:
        big_enough = float(f[2]) * float(f[3]) >= MIN_FACE_FRACTION * sw * sh
        if big_enough and (not USE_GEOMETRY or plausible_geometry(f)):
            return True
    return False