import joblib

import pandas as pd

from sklearn.metrics import (
    confusion_matrix
)

from src.config import (
    MODELS_DIR,
    METRICS_DIR
)

from src.database.repository import (
    insert_model_metrics
)


from sklearn.model_selection import (
    train_test_split
)

from src.data.loader import load_data

from src.features.tfidf_features import (
    create_tfidf_features
)

from src.classification.train import (
    train_logistic_regression
)

from src.classification.evaluation import (
    evaluate_model,
    print_report
)


def main():

    print("=" * 60)
    print("PRODUCT CATEGORY CLASSIFICATION")
    print("=" * 60)

    print("\nLoading data...")

    df = load_data()

    print(
        f"Dataset shape: {df.shape}"
    )

    print(
        "\nGenerating TF-IDF features..."
    )

    X, vectorizer = create_tfidf_features(
        df["clean_title"]
    )

    y = df["Category Label"]

    print(
        "\nSplitting train/test sets..."
    )

    X_train, X_test, y_train, y_test = (
        train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42,
            stratify=y
        )
    )

    print(
        f"Training samples: "
        f"{X_train.shape[0]}"
    )

    print(
        f"Testing samples: "
        f"{X_test.shape[0]}"
    )

    print(
        "\nTraining Logistic Regression..."
    )

    model = train_logistic_regression(
        X_train,
        y_train
    )

    print(
        "\nMaking predictions..."
    )

    y_pred = model.predict(
        X_test
    )

    metrics = evaluate_model(
        y_test,
        y_pred
    )

    METRICS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    metrics_df = pd.DataFrame(
        [metrics]
    )

    metrics_df.to_csv(
        METRICS_DIR /
        "classification_metrics.csv",
        index=False
    )

    insert_model_metrics(
        model_name="Logistic Regression",
        accuracy=metrics["accuracy"],
        precision=metrics["precision"],
        recall=metrics["recall"],
        f1_score=metrics["f1"],
        training_samples=X_train.shape[0]
    )

    print(
        "✅ Metrics saved to SQLite"
    )

    print(
        "✅ Metrics saved"
    )

    print("\nResults")
    print("-" * 30)

    for metric, value in metrics.items():

        print(
            f"{metric}: "
            f"{value:.4f}"
        )

    print(
        "\nClassification Report"
    )

    print("-" * 30)

    print_report(
        y_test,
        y_pred
    )

    classification_dir = (
        MODELS_DIR /
        "classification"
    )

    classification_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    model_path = (
        classification_dir /
        "logistic_regression.pkl"
    )

    vectorizer_path = (
        classification_dir /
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
        "\n✅ Model saved successfully"
    )

    print(
        f"Location: {model_path}"
    )

    print(
        "\n✅ Vectorizer saved successfully"
    )

    print(
        f"Location: {vectorizer_path}"
    )

    print(
        "\nClassification pipeline completed."
    )

    cm = confusion_matrix(
        y_test,
        y_pred
    )

    cm_df = pd.DataFrame(
        cm
    )

    cm_df.to_csv(
        METRICS_DIR /
        "confusion_matrix.csv",
        index=False
    )

    print(
        "✅ Confusion matrix saved"
    )

if __name__ == "__main__":
    main()