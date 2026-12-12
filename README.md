# SkinSaathi Vision

Skin type (oily / dry / normal) and acne (acne / clear) image analysis using
transfer learning (MobileNetV2). MVP of the SkinSaathi skincare app.
**Guidance only. Not a medical diagnosis.**

- **Live demo:** <https://skinsaathi-vision.streamlit.app/>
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
.venv\Scripts\activate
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
