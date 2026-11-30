import joblib

from sklearn.metrics.pairwise import (
    cosine_similarity
)

from src.config import MODELS_DIR


vectorizer = joblib.load(
    MODELS_DIR /
    "classification" /
    "tfidf_vectorizer.pkl"
)


def compare_products(
        product_a,
        product_b
):

    vectors = vectorizer.transform(
        [
            product_a,
            product_b
        ]
    )

    similarity = cosine_similarity(
        vectors[0],
        vectors[1]
    )[0][0]

    return float(similarity)