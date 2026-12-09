# Dataset Licences

| Dataset | URL | Licence | Images | Date accessed | Academic use OK? | Status |
|---|---|---|---|---|---|---|
| Oily, Dry and Normal Skin Types (author: Shakya Dissanayake) | https://www.kaggle.com/datasets/shakyadissanayake/oily-dry-and-normal-skin-types-dataset | Apache 2.0 | 3,152 (2,692 after cleaning) | 9 Dec 2026 | Yes | Used (skin type) |
| Facial Skin Analysis and Type Classification | to be added | to be checked | to be added | to be added | to be checked | Not used yet |
| ACNE04 | to be added | to be checked | to be added | to be added | to be checked | Not used yet |

Datasets are NOT included in this repository. Download them from the links above.

## Notes on the Oily, Dry and Normal Skin Types dataset

- Original split: train 2,756 / valid 262 / test 134 (about 87/8/4).
- Class counts before cleaning: dry 758, normal 1,274, oily 1,120.
- Perceptual hashing (including flipped and rotated versions) found 441 duplicate groups with 447 extra copies. 42 groups were shared between train, valid and test, and 13 groups had conflicting labels.
- Cleaning: one copy was kept per duplicate group and the 13 conflicting groups were removed. The remaining 2,692 images were re-split 70/15/15 (train 1,884 / valid 403 / test 405), stratified by class, with seed 42.
- Limitation: the dataset README gives no information about where the images came from or how they were labelled.
- Limitation: the hash check can miss cropped, slightly rotated or heavily brightened copies, and different photos of the same person may appear in more than one split.
- Limitation: the images are not Pakistan-specific.

## Own photos (Pakistan check set)

Not collected yet. Photos will only be taken from adults who give written consent. They are kept private, are never committed to this repository, and will not carry names. The consent form will state how long the photos are kept and whether they may be used for training.