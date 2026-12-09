from pathlib import Path

dirs = [
    "data", "my_photos", "notebooks", "src", "models", "tests",
    "reports/figures", "reports/splits", "docs",
]
for d in dirs:
    Path(d).mkdir(parents=True, exist_ok=True)

files = {
"data/.gitkeep": "",
"my_photos/.gitkeep": "",
"src/__init__.py": "",
"tests/__init__.py": "",

".gitignore": """# Data and private photos (never commit)
data/*
!data/.gitkeep
my_photos/*
!my_photos/.gitkeep
*.zip

# Secrets
.env
kaggle.json
*.key

# Python
__pycache__/
*.pyc
.ipynb_checkpoints/
.venv/
venv/

# OS / editor
.DS_Store
Thumbs.db
.vscode/

# Large training artifacts (keep only final models)
checkpoints/
*.h5
""",

"requirements.txt": """gradio
tensorflow-cpu
numpy
pillow
opencv-python-headless
scikit-learn
scikit-image
pandas
imagehash
matplotlib
pytest
""",

"src/config.py": '''from pathlib import Path

SEED = 42
IMG_SIZE = (224, 224)
ROOT = Path(__file__).resolve().parent.parent
MODELS_DIR = ROOT / "models"
SKIN_CLASSES = ["dry", "normal", "oily"]
ACNE_CLASSES = ["clear", "acne"]
CONF_THRESHOLD = 0.5
MAX_IMAGE_SIDE = 2000
''',

"src/preprocess.py": '"""Resize/normalise images the same way for every source."""\n',
"src/quality.py": '"""Photo quality check (blur, dark, bright) and face detection."""\n',
"src/predict.py": '"""analyze(image) -> dict with status, skin_type, acne, confidence, tips."""\n',
"src/tips.py": '''TIPS = {
    "oily": "Gentle foaming cleanser, oil-free moisturiser, daily sunscreen.",
    "dry": "Mild hydrating cleanser, rich moisturiser, daily sunscreen.",
    "normal": "Gentle cleanser, light moisturiser, daily sunscreen.",
}
DISCLAIMER = ("Guidance only, not a medical diagnosis. "
              "For persistent or severe acne, see a dermatologist.")
''',

"app.py": '"""Gradio app entry point. Logic lives in src/predict.py."""\n',

"tests/test_quality.py": "# tests for src/quality.py\n",
"tests/test_predict.py": "# tests for src/predict.py\n",
"tests/test_app.py": "# tests for app.py\n",

"reports/results.csv": "experiment,task,model,split,accuracy,macro_f1,notes\n",

"LICENSE_NOTES.md": """# Dataset Licences

| Dataset | URL | Licence | Images | Date accessed | Academic use OK? |
|---|---|---|---|---|---|
| Oily, Dry and Normal Skin Types | | | | | |
| Facial Skin Analysis and Type Classification | | | | | |
| ACNE04 | | | | | |

Datasets are NOT included in this repository. Download them from the links above.
""",

"AI_DISCLOSURE.md": """# AI Tool Disclosure

| Tool | Used for | What I did myself |
|---|---|---|
| Claude (Anthropic) | Planning guidance, code help | Ran, tested, modified and understood all code |
""",

"docs/weekly_log.md": """# Weekly Log (SOP Appendix B)

## Week 11
- Done:
- Problems:
- Next:

## Week 12
## Week 13
## Week 14
## Week 15
""",

"docs/user_guide.md": "# SkinSaathi Vision: User Guide\n\n(To be completed in Week 15)\n",

"README.md": """# SkinSaathi Vision

Skin type (oily / dry / normal) and acne (acne / clear) image analysis using
transfer learning (MobileNetV2). MVP of the SkinSaathi skincare app.
**Guidance only. Not a medical diagnosis.**

- **Live demo:** <add Hugging Face Space link>
- **Author:** Iqra Parveen (4605-FOC/BSSE/F23(A))
- **Track:** B (Product)

## Results (test set)

| Model | Skin type macro-F1 | Acne F1 |
|---|---|---|
| Majority class | | |
| Colour + HOG + SVM | | |
| MobileNetV2 (transfer learning) | | |

## Project structure
See folders: `src/` (logic), `notebooks/` (experiments), `tests/`, `reports/`, `models/`.

## Setup
```bash
git clone <repo-url>
cd skinsaathi-vision
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
python app.py
```

## Run tests
```bash
pytest
```

## Reproduce training
1. Download the datasets listed in `LICENSE_NOTES.md` into `data/`.
2. Run notebooks `01` to `04` in order (Google Colab with T4 GPU recommended).

## Datasets and licences
See `LICENSE_NOTES.md`. Datasets are not redistributed here.

## Privacy
Uploaded photos are processed in memory and never stored. No personal photos
or API keys are included in this repository.

## Limitations
Small public datasets, subjective skin-type labels, possible skin-tone bias,
and a risk that the acne model learns dataset style rather than acne.
See the final report for details.

## AI disclosure
See `AI_DISCLOSURE.md`.
""",
}

for path, content in files.items():
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    if not p.exists() or path in (".gitignore", "README.md"):
        p.write_text(content, encoding="utf-8")

print("Repo structure created.")