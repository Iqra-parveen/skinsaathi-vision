from pathlib import Path

import numpy as np
import pytest
from PIL import Image, ImageOps

from src.predict import analyze


def noise_image(size=400, seed=0):
    rng = np.random.default_rng(seed)
    return rng.integers(0, 256, (size, size, 3), dtype=np.uint8)


def test_none_is_handled():
    r = analyze(None)
    assert r["status"] == "error"
    assert "disclaimer" in r


def test_corrupt_input_is_handled():
    r = analyze(b"this is not an image")
    assert r["status"] == "error"


def test_tiny_image_asks_for_retake():
    r = analyze(noise_image(size=50))
    assert r["status"] == "retake"


def test_dark_image_asks_for_retake():
    dark = (noise_image() * 0.1).astype(np.uint8)
    r = analyze(dark)
    assert r["status"] == "retake"
    assert "too dark" in r["problems"]


def test_image_without_face_asks_for_retake():
    r = analyze(noise_image())
    assert r["status"] == "retake"
    assert "face" in r["message"].lower()


def test_huge_image_does_not_crash():
    r = analyze(noise_image(size=3000))
    assert r["status"] in ("ok", "retake")


GOOD_PHOTO = Path("my_photos/good/good.jpg")


@pytest.mark.skipif(not GOOD_PHOTO.exists(), reason="private test photo not on this computer")
def test_real_face_photo_gives_valid_result():
    img = ImageOps.exif_transpose(Image.open(GOOD_PHOTO))
    r = analyze(img)
    assert r["status"] == "ok"
    for key in ["skin_type", "skin_conf", "acne", "acne_conf", "tips", "disclaimer"]:
        assert key in r
    assert 0.0 <= r["skin_conf"] <= 1.0
    assert 0.0 <= r["acne_conf"] <= 1.0