"""Photo quality check: blur, too dark, too bright, and a face check."""
import cv2
import numpy as np

_CASCADE = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

BLUR_THR = 100.0     # to be tuned on your own photos
DARK_THR = 60
BRIGHT_THR = 200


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


def has_face(img_rgb):
    gray = _gray(img_rgb)
    faces = _CASCADE.detectMultiScale(gray, 1.1, 5, minSize=(60, 60))
    return len(faces) > 0