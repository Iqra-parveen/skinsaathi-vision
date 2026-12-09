from pathlib import Path

SEED = 42
IMG_SIZE = (224, 224)
ROOT = Path(__file__).resolve().parent.parent
MODELS_DIR = ROOT / "models"
SKIN_CLASSES = ["dry", "normal", "oily"]
ACNE_CLASSES = ["clear", "acne"]
CONF_THRESHOLD = 0.5
MAX_IMAGE_SIDE = 2000
