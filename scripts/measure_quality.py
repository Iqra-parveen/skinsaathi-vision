import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
from PIL import Image, ImageOps
from src.quality import check_quality, has_face

for group in ["good", "bad"]:
    print("\n==", group, "==")
    for f in sorted((Path("my_photos") / group).glob("*")):
        if f.suffix.lower() not in {".jpg", ".jpeg", ".png"}:
            continue
        img = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
        arr = np.array(img)
        problems, m = check_quality(arr)
        print(f.name, m, "face:", has_face(arr), "flags:", problems)

f = Path("my_photos/no_face_sharp.jpg")
if f.exists():
    arr = np.array(ImageOps.exif_transpose(Image.open(f)).convert("RGB"))
    print("\nno_face_sharp.jpg face found:", has_face(arr), "(should be False)")