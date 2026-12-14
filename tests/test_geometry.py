import numpy as np

from src.quality import plausible_geometry


def row(box, r, l, n, mr, ml, s=0.99):
    return np.array([*box, *r, *l, *n, *mr, *ml, s])


BOX = (100, 100, 200, 240)


def test_normal_face_is_accepted():
    assert plausible_geometry(row(BOX, (160, 190), (240, 190), (200, 230), (170, 280), (230, 280)))


def test_upside_down_face_is_rejected():
    assert not plausible_geometry(row(BOX, (160, 280), (240, 280), (200, 230), (170, 190), (230, 190)))


def test_nose_above_eyes_is_rejected():
    assert not plausible_geometry(row(BOX, (160, 190), (240, 190), (200, 170), (170, 280), (230, 280)))


def test_mouth_above_nose_is_rejected():
    assert not plausible_geometry(row(BOX, (160, 190), (240, 190), (200, 260), (170, 220), (230, 220)))