"""analyze(image) -> dict.

Steps: check the photo is usable, check there is a face, run the skin type
model and the acne model, then add care tips.
"""
import json

import numpy as np
from PIL import Image

from src import config
from src.quality import check_quality, has_face
from src.tips import SKIN_TIPS, ACNE_TIPS, UNSURE_TIP, DISCLAIMER

MIN_SIDE = 100          # smaller photos are rejected
_models = {}            # models are loaded once, then reused


def _load_models():
    if not _models:
        import tensorflow as tf
        _models["skin"] = tf.keras.models.load_model(config.MODELS_DIR / "skin_type.keras")
        _models["acne"] = tf.keras.models.load_model(config.MODELS_DIR / "acne.keras")
        with open(config.MODELS_DIR / "class_names.json") as f:
            _models["skin_names"] = json.load(f)
        _models["acne_names"] = config.ACNE_CLASSES_TRAINED
    return _models


def _to_rgb_array(image):
    """Turn a PIL image or numpy array into an RGB uint8 array. Raises ValueError."""
    if image is None:
        raise ValueError("No photo was given.")
    if isinstance(image, Image.Image):
        image = np.array(image.convert("RGB"))
    arr = np.asarray(image)
    if arr.ndim == 2:                       # grey photo
        arr = np.stack([arr] * 3, axis=-1)
    if arr.ndim != 3 or arr.shape[2] not in (3, 4):
        raise ValueError("This file is not a normal photo.")
    arr = arr[:, :, :3]                     # drop transparency if present
    if arr.dtype != np.uint8:
        arr = np.clip(arr, 0, 255).astype(np.uint8)
    return arr


def _shrink_if_huge(arr):
    h, w = arr.shape[:2]
    biggest = max(h, w)
    if biggest <= config.MAX_IMAGE_SIDE:
        return arr
    k = config.MAX_IMAGE_SIDE / biggest
    img = Image.fromarray(arr).resize((int(w * k), int(h * k)))
    return np.array(img)


def _result(status, message, **extra):
    out = {"status": status, "message": message, "disclaimer": DISCLAIMER}
    out.update(extra)
    return out


def analyze(image):
    """Return a dict. status is 'ok', 'retake' or 'error'."""
    # 1. Read the photo
    try:
        arr = _to_rgb_array(image)
    except Exception:
        return _result("error", "Could not read this file. Please upload a normal photo (JPG or PNG).")

    h, w = arr.shape[:2]
    if min(h, w) < MIN_SIDE:
        return _result("retake", "The photo is too small. Please use a bigger photo.")
    arr = _shrink_if_huge(arr)

    # 2. Photo quality
    problems, numbers = check_quality(arr)
    if problems:
        return _result("retake",
                       "Please retake the photo. It is " + " and ".join(problems) + ".",
                       problems=problems, measurements=numbers)

    # 3. Face check
    if not has_face(arr):
        return _result("retake", "No face found. Face the camera, with your whole face in the photo.")

    # 4. Models
    import tensorflow as tf
    m = _load_models()
    x = tf.image.resize(arr.astype("float32"), config.IMG_SIZE)[None]   # same resize as training
    skin_p = m["skin"](x, training=False).numpy()[0]
    acne_p = m["acne"](x, training=False).numpy()[0]

    skin_i, acne_i = int(skin_p.argmax()), int(acne_p.argmax())
    skin_name, acne_name = m["skin_names"][skin_i], m["acne_names"][acne_i]
    skin_conf, acne_conf = float(skin_p[skin_i]), float(acne_p[acne_i])

    # 5. Tips
    if skin_conf < config.CONF_THRESHOLD:
        skin_label = "not sure"
        tips = UNSURE_TIP + " " + ACNE_TIPS[acne_name]
    else:
        skin_label = skin_name
        tips = SKIN_TIPS[skin_name] + " " + ACNE_TIPS[acne_name]

    return _result("ok", "Done.",
                   skin_type=skin_label, skin_conf=skin_conf,
                   acne=acne_name, acne_conf=acne_conf,
                   tips=tips, measurements=numbers)