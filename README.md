# SkinSaathi Vision

Skin type (dry / normal / oily) and acne (acne / clear) guidance from a face photo, using transfer learning (MobileNetV2). MVP of the SkinSaathi app. **Guidance only. Not a medical diagnosis.**

- **Live demo:** https://skinsaathi-vision.streamlit.app/ (free hosting: if it is asleep, click the wake-up button)
- **Author:** Iqra Parveen (4605-FOC/BSSE/F23(A)). Solo team: [add instructor approval date]
- **Track:** B (Product)

## Results (held-out test set, used once)

| Task | Model | Accuracy | Macro-F1 / F1 |
|---|---|---|---|
| Skin type | Majority class | 0.437 | 0.203 |
| Skin type | Colour + HOG + SVM | 0.575 | 0.559 |
| Skin type | MobileNetV2 (fine-tuned) | 0.667 | 0.659 |
| Acne | MobileNetV2 (fine-tuned) | 0.993 | 0.993 |

Photo quality check (computer-made poor photos, held-out set): 98% of poor photos flagged, 10% of good photos wrongly flagged. Response time on the hosted app: mean 0.53 s. Automated tests: 12 passing.

## Model summary
- **Intended use:** a first, simple guide to skin type and visible acne for young adults. Not for diagnosis.
- **Training data:** two public datasets (see `data/README.md`).
- **Metrics:** accuracy, macro-F1, per-class precision and recall, confusion matrix.
- **Known limits:** the skin type target of macro-F1 0.70 was not met; the acne score may partly reflect the image source; the data is not Pakistan-specific; skin tone coverage was not checked.

## Project structure
`app.py` (old Gradio version), `streamlit_app.py` (deployed app), `src/` (logic), `notebooks/`, `scripts/`, `tests/`, `models/`, `reports/`, `docs/`.

## Run it
```bash
git clone https://github.com/Iqra-parveen/skinsaathi-vision.git
cd skinsaathi-vision
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Run the tests
```bash
pip install pytest
pytest -q
```

## Reproduce training
Download the data (see `data/README.md`), then run notebooks 03 and 04 in Google Colab with a T4 GPU. Seed 42 is used throughout.

## Privacy
Uploaded photos are processed in memory and are not saved by the app. The hosting service may keep a temporary copy until the server restarts. No keys or personal photos are in this repository.

## AI-use statement
See `AI_DISCLOSURE.md`.