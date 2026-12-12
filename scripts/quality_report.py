import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
from PIL import Image, ImageOps
from src.quality import check_quality

EXTS = {".jpg", ".jpeg", ".png"}


def run(folder):
    results = []
    for f in sorted(Path(folder).glob("*")):
        if f.suffix.lower() not in EXTS or f.name.startswith("fake_"):
            continue
        arr = np.array(ImageOps.exif_transpose(Image.open(f)).convert("RGB"))
        problems, m = check_quality(arr)
        results.append((f.name, m["blur"], m["brightness"], problems))
    return results


good = run("my_photos/good")
bad = run("my_photos/bad")

caught = sum(1 for r in bad if r[3])
wrong = sum(1 for r in good if r[3])

print("\nBAD photos that were NOT caught:")
for r in bad:
    if not r[3]:
        print("  ", r[0], "blur", r[1], "brightness", r[2])

print("\nGOOD photos wrongly flagged:")
for r in good:
    if r[3]:
        print("  ", r[0], "blur", r[1], "brightness", r[2], r[3])

print("\n--- RESULT ---")
if bad:
    print(f"Poor photos caught: {caught} of {len(bad)} = {caught / len(bad):.0%}   (target 90% or more)")
if good:
    print(f"Good photos wrongly flagged: {wrong} of {len(good)} = {wrong / len(good):.0%}   (target 10% or less)")