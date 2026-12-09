from pathlib import Path
from collections import Counter

types = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
counts = Counter()

for file in Path(".").rglob("*"):
    if file.suffix.lower() in types:
        counts[str(file.parent)] += 1

for folder, number in sorted(counts.items()):
    print(folder, number)

print("Total:", sum(counts.values()))