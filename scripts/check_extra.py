import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
from PIL import Image, ImageOps
from src.quality import has_face

for f in sorted(Path("my_photos/extra").glob("*")):
    if f.suffix.lower() in {".jpg", ".jpeg", ".png"}:
        arr = np.array(ImageOps.exif_transpose(Image.open(f)).convert("RGB"))
        print(f.name, "face:", has_face(arr))