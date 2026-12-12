import cv2
import numpy as np

from src.quality import check_quality, has_face


def noise_image(size=400, seed=0):
    rng = np.random.default_rng(seed)
    return rng.integers(0, 256, (size, size, 3), dtype=np.uint8)


def test_sharp_normal_image_has_no_problems():
    problems, _ = check_quality(noise_image())
    assert problems == []


def test_blurry_image_is_flagged():
    blurred = cv2.GaussianBlur(noise_image(), (0, 0), 10)
    problems, _ = check_quality(blurred)
    assert "blurry" in problems


def test_dark_image_is_flagged():
    dark = (noise_image() * 0.1).astype(np.uint8)
    problems, _ = check_quality(dark)
    assert "too dark" in problems


def test_bright_image_is_flagged():
    bright = np.full((400, 400, 3), 250, dtype=np.uint8)
    problems, _ = check_quality(bright)
    assert "too bright" in problems


def test_image_without_face_has_no_face():
    assert has_face(noise_image()) is False