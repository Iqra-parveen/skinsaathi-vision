import random
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
from src.quality import check_quality

# Change this path if your clean_data folder is somewhere else
SRC = Path(r"D:\IQRA\SkinSaathi\ai\clean_data\test")
files = sorted(p for p in SRC.rglob("*")
               if p.suffix.lower() in {".jpg", ".jpeg", ".png"})
N = 50
if len(files) < 4 * N:
    raise SystemExit(f"Need {4 * N} images, found {len(files)}. Check the path.")

random.seed(7)
random.shuffle(files)
sets = {
    "good_tune": files[:N],
    "poor_tune": files[N:2 * N],
    "good_eval": files[2 * N:3 * N],
    "poor_eval": files[3 * N:4 * N],
}


def measure(img):
    _, m = check_quality(np.array(img.convert("RGB")))
    return m["blur"], m["brightness"]


def make_poor(f, i):
    img = Image.open(f).convert("RGB")
    if i % 2 == 0:
        return ImageEnhance.Brightness(img).enhance(random.uniform(0.2, 0.4))
    return img.filter(ImageFilter.GaussianBlur(random.uniform(2, 5)))


data = {}
for name, fs in sets.items():
    if name.startswith("good"):
        data[name] = [(f.name, *measure(Image.open(f))) for f in fs]
    else:
        data[name] = [(f.name, *measure(make_poor(f, i))) for i, f in enumerate(fs)]


def flagged(row, blur_t, dark_t, bright_t):
    _, blur, mean = row
    return blur < blur_t or mean < dark_t or mean > bright_t


def rates(good, poor, blur_t, dark_t, bright_t):
    wrong = sum(flagged(r, blur_t, dark_t, bright_t) for r in good) / len(good)
    caught = sum(flagged(r, blur_t, dark_t, bright_t) for r in poor) / len(poor)
    return caught, wrong


best = None
for blur_t in [30, 40, 50, 60, 70, 80, 100]:
    for dark_t in [35, 40, 45, 50, 55, 60]:
        for bright_t in [200, 205, 210, 215, 220, 225]:
            caught, wrong = rates(data["good_tune"], data["poor_tune"],
                                  blur_t, dark_t, bright_t)
            ok = caught >= 0.90 and wrong <= 0.10
            key = (ok, caught - wrong, blur_t, dark_t, -bright_t)
            if best is None or key > best[0]:
                best = (key, blur_t, dark_t, bright_t)

_, blur_t, dark_t, bright_t = best
print(f"\nChosen limits: BLUR_THR = {blur_t}, DARK_THR = {dark_t}, BRIGHT_THR = {bright_t}")

c, w = rates(data["good_tune"], data["poor_tune"], blur_t, dark_t, bright_t)
print(f"Tuning set:  poor caught {c:.0%}, good wrongly flagged {w:.0%}")

c, w = rates(data["good_eval"], data["poor_eval"], blur_t, dark_t, bright_t)
print(f"NEW photos:  poor caught {c:.0%}, good wrongly flagged {w:.0%}   <- report this one")

print("\nGood photos wrongly flagged on the new set:")
for r in data["good_eval"]:
    if flagged(r, blur_t, dark_t, bright_t):
        print("  ", r)