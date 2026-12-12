# Dataset Licences

| Dataset | URL | Licence | Images | Date accessed | Academic use OK? | Status |
|---|---|---|---|---|---|---|
| Oily, Dry and Normal Skin Types (author: Shakya Dissanayake) | https://www.kaggle.com/datasets/shakyadissanayake/oily-dry-and-normal-skin-types-dataset | Apache 2.0 | 3,152 (2,692 after cleaning) | 9 Dec 2026 | Yes | Used (skin type, and clear images for acne) |
| ACNE04 (Hugging Face copy: Layered-Labs/ACNE04) | https://huggingface.co/datasets/Layered-Labs/ACNE04 | Academic/research use only (per original authors) | 1,457 (1,419 after removing duplicates) | 11 Dec 2026 | Yes | Used (acne) |
| Facial Skin Analysis and Type Classification | not found | not checked | - | - | - | Not used (see note below) |

Datasets are NOT included in this repository. Download them from the links above.

## Notes on the Oily, Dry and Normal Skin Types dataset

- Original split: train 2,756 / valid 262 / test 134 (about 87/8/4).
- Class counts before cleaning: dry 758, normal 1,274, oily 1,120.
- Perceptual hashing (including flipped and rotated versions) found 441 duplicate groups with 447 extra copies. 42 groups were shared between train, valid and test, and 13 groups had conflicting labels.
- Cleaning: one copy was kept per duplicate group and the 13 conflicting groups were removed. The remaining 2,692 images were re-split 70/15/15 (train 1,884 / valid 403 / test 405), stratified by class, with seed 42.
- Limitation: the dataset README gives no information about where the images came from or how they were labelled.
- Limitation: the hash check can miss cropped, slightly rotated or heavily brightened copies, and different photos of the same person may appear in more than one split.
- Limitation: the images are not Pakistan-specific.

## Notes on ACNE04

- All ACNE04 images show acne, so they are labelled "acne". Clear images come from the skin type dataset.
- 38 duplicate images were removed (1,457 to 1,419). The same number of clear images was chosen, and both classes were split 70/15/15 (train 993 / valid 213 / test 213 per class).
- A simple test using only blurred 8x8 thumbnails could tell the two sources apart 89% of the time (0.894). Colour normalising (0.880), grayscale (0.899) and face cropping (0.939) did not fix this.
- So the acne score may be partly caused by the source of the photos. Grad-CAM and own-photo tests are used to check this.
- Limitation: the images are not Pakistan-specific.

## Note on the unused dataset

The proposal also listed "Facial Skin Analysis and Type Classification". A page for it could not be confirmed, and one skin type dataset was enough for the project, so it was not used. This is stated as a limitation in the report.

## Own photos (Pakistan check set)

Not collected yet. Photos will only be taken from adults who give written consent. They are kept private, are never committed to this repository, and will not carry names. The consent form will state how long the photos are kept and whether they may be used for training.