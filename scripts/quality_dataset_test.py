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
if len(files) < 40:
    raise SystemExit(f"Only {len(files)} images found in {SRC}. Check the path.")

random.seed(42)
random.shuffle(files)
good_files, bad_files = files[:20], files[20:40]     # different images


def measure(img):
    problems, m = check_quality(np.array(img.convert("RGB")))
    return problems, m


print("Image sizes of the good set (width x height):",
      sorted({Image.open(f).size for f in good_files})[:5])

# Good photos: untouched
wrong = []
for f in good_files:
    problems, m = measure(Image.open(f))
    if problems:
        wrong.append((f.name, m, problems))

# Poor photos: half dark, half blurry
missed = []
for i, f in enumerate(bad_files):
    img = Image.open(f).convert("RGB")
    if i % 2 == 0:
        img = ImageEnhance.Brightness(img).enhance(random.uniform(0.2, 0.4))
        kind = "dark"
    else:
        img = img.filter(ImageFilter.GaussianBlur(random.uniform(2, 5)))
        kind = "blurry"
    problems, m = measure(img)
    if not problems:
        missed.append((f.name, kind, m))

print("\nGOOD photos wrongly flagged:")
for r in wrong:
    print("  ", r)
print("\nPOOR photos NOT caught:")
for r in missed:
    print("  ", r)

print("\n--- RESULT ---")
print(f"Poor photos caught: {20 - len(missed)} of 20 = {(20 - len(missed)) / 20:.0%}  (target 90% or more)")
print(f"Good photos wrongly flagged: {len(wrong)} of 20 = {len(wrong) / 20:.0%}  (target 10% or less)")