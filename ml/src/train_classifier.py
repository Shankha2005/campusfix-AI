import os

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from ml.src.text_preprocessing import normalize_text


ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DATA_PATH = os.path.join(ROOT_DIR, "ml", "data", "complaint_training_data.csv")
MODELS_DIR = os.path.join(ROOT_DIR, "ml", "models")

CATEGORY_MODEL_PATH = os.path.join(MODELS_DIR, "category_classifier.pkl")
VECTORIZER_PATH = os.path.join(MODELS_DIR, "vectorizer.pkl")


def train_category_classifier():
    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(f"Training data not found: {DATA_PATH}")

    df = pd.read_csv(DATA_PATH)

    if "text" not in df.columns or "category" not in df.columns:
        raise ValueError("Training CSV must contain text and category columns")

    texts = df["text"].fillna("").apply(normalize_text)
    labels = df["category"]

    vectorizer = TfidfVectorizer(ngram_range=(1, 2), min_df=1)
    x_train = vectorizer.fit_transform(texts)

    model = LogisticRegression(max_iter=1000)
    model.fit(x_train, labels)

    os.makedirs(MODELS_DIR, exist_ok=True)

    joblib.dump(model, CATEGORY_MODEL_PATH)
    joblib.dump(vectorizer, VECTORIZER_PATH)

    return {
        "message": "Category classifier trained successfully",
        "samples": len(df),
        "model_path": CATEGORY_MODEL_PATH,
        "vectorizer_path": VECTORIZER_PATH,
    }


if __name__ == "__main__":
    result = train_category_classifier()
    print(result)