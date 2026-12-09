import random, shutil
from pathlib import Path
from collections import defaultdict
from PIL import Image, ImageOps
import imagehash

types = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
source, output = Path("Oily-Dry-Skin-Types"), Path("clean_data")

def fingerprint(path):
    image = Image.open(path).convert("RGB")
    hashes = []
    for version in (image, ImageOps.mirror(image)):
        for angle in (0, 90, 180, 270):
            turned = version.rotate(angle, expand=True)
            hashes.append(str(imagehash.phash(turned)))
    return min(hashes)

if output.exists():
    raise SystemExit("clean_data already exists. Rename it first.")

groups = defaultdict(list)
for file in sorted(source.rglob("*")):
    if file.suffix.lower() in types:
        groups[fingerprint(file)].append(file)

by_label = defaultdict(list)
for key, files in sorted(groups.items()):
    if len({f.parent.name for f in files}) == 1:  # skip conflicting labels
        by_label[files[0].parent.name].append(files[0])  # keep one copy

random.seed(42)  # same split every time
for label, files in sorted(by_label.items()):
    random.shuffle(files)
    first = round(len(files) * 0.70)
    second = first + round(len(files) * 0.15)
    parts = {"train": files[:first], "valid": files[first:second],
             "test": files[second:]}
    for split, items in parts.items():
        folder = output / split / label
        folder.mkdir(parents=True, exist_ok=True)
        for number, file in enumerate(items):
            name = f"{label}_{number:04d}{file.suffix.lower()}"
            shutil.copy2(file, folder / name)
        print(split, label, len(items))