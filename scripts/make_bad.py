from pathlib import Path
from PIL import Image, ImageOps, ImageFilter, ImageEnhance

good = Path("my_photos/good")
bad = Path("my_photos/bad")
bad.mkdir(exist_ok=True)

for f in sorted(good.glob("*")):
    if f.suffix.lower() not in {".jpg", ".jpeg", ".png"}:
        continue
    img = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
    ImageEnhance.Brightness(img).enhance(0.25).save(bad / f"fake_dark_{f.stem}.jpg")
    img.filter(ImageFilter.GaussianBlur(8)).save(bad / f"fake_blur_{f.stem}.jpg")
print("Fake bad photos made in my_photos/bad")