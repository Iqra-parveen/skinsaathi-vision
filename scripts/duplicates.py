from pathlib import Path
from collections import defaultdict
from PIL import Image, ImageOps
import imagehash

types = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

def fingerprint(path):
    image = Image.open(path).convert("RGB")
    hashes = []
    for version in (image, ImageOps.mirror(image)):
        for angle in (0, 90, 180, 270):
            turned = version.rotate(angle, expand=True)
            hashes.append(str(imagehash.phash(turned)))
    return min(hashes)

groups = defaultdict(list)
for file in Path("Oily-Dry-Skin-Types").rglob("*"):
    if file.suffix.lower() in types:
        groups[fingerprint(file)].append(file)

duplicates = [g for g in groups.values() if len(g) > 1]
extra = sum(len(g) - 1 for g in duplicates)
across_splits = sum(len({f.parts[1] for f in g}) > 1 for g in duplicates)
across_labels = sum(len({f.parts[2] for f in g}) > 1 for g in duplicates)

with open("duplicates.txt", "w", encoding="utf-8") as report:
    for number, group in enumerate(duplicates, 1):
        report.write(f"Group {number}\n")
        for file in group:
            report.write(f"  {file}\n")

print("Duplicate groups:", len(duplicates))
print("Extra copies:", extra)
print("Groups across train/valid/test:", across_splits)
print("Groups with different labels:", across_labels)