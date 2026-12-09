from pathlib import Path
import numpy as np
from PIL import Image
from skimage.feature import hog
from sklearn.dummy import DummyClassifier
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

def features(path):
    image = Image.open(path).convert("RGB").resize((128, 128))
    gray = np.array(image.convert("L"))
    shape = hog(gray, orientations=9, pixels_per_cell=(16, 16),
                cells_per_block=(2, 2))          # texture
    hsv = np.array(image.convert("HSV"))
    colour = [np.histogram(hsv[:, :, i], bins=16, range=(0, 256),
                           density=True)[0] for i in range(3)]
    return np.concatenate([shape, *colour])

def load(split):
    X, y = [], []
    for file in sorted(Path("clean_data", split).rglob("*")):
        if file.is_file():
            X.append(features(file))
            y.append(file.parent.name)
    return np.array(X), np.array(y)

X_train, y_train = load("train")
X_valid, y_valid = load("valid")

models = {
    "Majority class": DummyClassifier(strategy="most_frequent"),
    "HOG + colour SVM": make_pipeline(StandardScaler(),
                                      SVC(class_weight="balanced")),
}

for name, model in models.items():
    model.fit(X_train, y_train)
    predicted = model.predict(X_valid)
    print("\n", name)
    print(classification_report(y_valid, predicted, digits=3, zero_division=0))
    print(confusion_matrix(y_valid, predicted))