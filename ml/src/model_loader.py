import os

import joblib


def load_pickle_model(path: str):
    if not os.path.exists(path):
        return None

    return joblib.load(path)


def save_pickle_model(model, path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    joblib.dump(model, path)