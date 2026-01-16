import joblib
import numpy as np
from sklearn.datasets import make_classification
from sklearn.ensemble import GradientBoostingClassifier
from .config import MODEL_PATH, N_ESTIMATORS, RANDOM_STATE


def train() -> None:
    X, y = make_classification(n_samples=600, n_features=8, random_state=RANDOM_STATE)
    clf = GradientBoostingClassifier(n_estimators=N_ESTIMATORS, random_state=RANDOM_STATE)
    clf.fit(X, y)
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(clf, MODEL_PATH)


if __name__ == '__main__':
    train()
