import joblib

from src.config import MODELS_DIR


MODEL_PATH = (
    MODELS_DIR /
    "classification" /
    "logistic_regression.pkl"
)

VECTORIZER_PATH = (
    MODELS_DIR /
    "classification" /
    "tfidf_vectorizer.pkl"
)

model = joblib.load(
    MODEL_PATH
)

vectorizer = joblib.load(
    VECTORIZER_PATH
)


def predict_category(
        text: str
):

    X = vectorizer.transform(
        [text]
    )

    prediction = model.predict(X)[0]

    confidence = (
        model.predict_proba(X)
        .max()
    )

    return {
        "category": prediction,
        "confidence": float(confidence)
    }