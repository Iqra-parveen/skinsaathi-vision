import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
from PIL import Image, ImageOps
from src.quality import has_face

folder = Path("my_photos/extra")
print("Looking in:", folder.resolve())
if not folder.exists():
    raise SystemExit("Folder not found. Make it with: mkdir my_photos\\extra")

files = sorted(p for p in folder.iterdir() if p.is_file())
if not files:
    raise SystemExit("The folder is empty. Put the pictures in it.")

for f in files:
    try:
        arr = np.array(ImageOps.exif_transpose(Image.open(f)).convert("RGB"))
    except Exception as e:
        print(f.name, "-> could not open this file:", e)
        continue
    print(f.name, "face:", has_face(arr))