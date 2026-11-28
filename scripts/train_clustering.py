from pathlib import Path

import joblib

from src.config import (
    MODELS_DIR,
    PROCESSED_DATA_DIR
)

from src.data.loader import load_data

from src.features.tfidf_features import (
    create_tfidf_features
)

from src.clustering.kmeans_model import (
    train_kmeans
)

from src.clustering.evaluation import (
    evaluate_clustering
)


def main():

    print("=" * 60)
    print("PRODUCT CLUSTERING PIPELINE")
    print("=" * 60)

    print("\nLoading data...")

    df = load_data()

    print(f"Dataset shape: {df.shape}")

    print("\nGenerating TF-IDF features...")

    X, vectorizer = create_tfidf_features(
        df["clean_title"]
    )

    print(
        f"TF-IDF matrix shape: {X.shape}"
    )

    print("\nTraining K-Means model...")

    model, labels = train_kmeans(
        X,
        n_clusters=50
    )

    print("\nEvaluating clustering...")

    score = evaluate_clustering(
        X,
        labels
    )

    print(
        f"Silhouette Score: {score:.4f}"
    )

    # --------------------------------------------------
    # Save model artifacts
    # --------------------------------------------------

    clustering_dir = (
        MODELS_DIR / "clustering"
    )

    clustering_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    model_path = (
        clustering_dir /
        "kmeans_model.pkl"
    )

    vectorizer_path = (
        clustering_dir /
        "tfidf_vectorizer.pkl"
    )

    joblib.dump(
        model,
        model_path
    )

    joblib.dump(
        vectorizer,
        vectorizer_path
    )

    print(
        f"\n✅ Model saved: {model_path}"
    )

    print(
        f"✅ Vectorizer saved: {vectorizer_path}"
    )

    # --------------------------------------------------
    # Save clustering results
    # --------------------------------------------------

    PROCESSED_DATA_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    df["predicted_cluster"] = labels

    results_path = (
        PROCESSED_DATA_DIR /
        "clustering_results.csv"
    )

    df.to_csv(
        results_path,
        index=False
    )

    print(
        f"✅ Results saved: {results_path}"
    )

    # --------------------------------------------------
    # Preview
    # --------------------------------------------------

    print("\nSample clustered products:")
    print("-" * 60)

    print(
        df[
            [
                "Product Title",
                "predicted_cluster"
            ]
        ]
        .head(20)
    )

    print("\nPipeline completed successfully.")


if __name__ == "__main__":
    main()