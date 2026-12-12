import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from PIL import Image, ImageOps
from src.predict import analyze

for name in ["me_good.jpg", "me_bad.jpg", "no_face.jpg"]:
    path = Path("my_photos") / name
    if not path.exists():
        print(name, "-> file not found, skipping")
        continue
    img = ImageOps.exif_transpose(Image.open(path))   # fixes phone photo rotation
    r = analyze(img)
    print("\n", name)
    for key, value in r.items():
        print("  ", key, ":", value)