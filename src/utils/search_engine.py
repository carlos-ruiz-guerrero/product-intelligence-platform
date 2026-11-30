import joblib

from sklearn.metrics.pairwise import cosine_similarity

from src.config import MODELS_DIR
from src.data.loader import load_data


df = load_data()

vectorizer = joblib.load(
    MODELS_DIR /
    "classification" /
    "tfidf_vectorizer.pkl"
)

X = vectorizer.transform(
    df["clean_title"]
)


def find_similar_products(
        query,
        top_n=5
):

    query_vector = vectorizer.transform(
        [query]
    )

    similarities = cosine_similarity(
        query_vector,
        X
    ).flatten()

    results = df.copy()

    results["similarity"] = similarities

    return (
        results
        .sort_values(
            "similarity",
            ascending=False
        )
        .head(top_n)
    )