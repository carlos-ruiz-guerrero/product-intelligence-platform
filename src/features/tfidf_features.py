from sklearn.feature_extraction.text import (
    TfidfVectorizer
)


def create_tfidf_features(
        texts,
        max_features=5000
):

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2),
        max_features=max_features
    )

    X = vectorizer.fit_transform(
        texts
    )

    return X, vectorizer