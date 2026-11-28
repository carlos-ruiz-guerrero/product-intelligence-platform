from sklearn.metrics import (
    accuracy_score,
    precision_recall_fscore_support,
    classification_report
)


def evaluate_model(
        y_true,
        y_pred
):
    """
    Calculate classification metrics.
    """

    accuracy = accuracy_score(
        y_true,
        y_pred
    )

    precision, recall, f1, _ = (
        precision_recall_fscore_support(
            y_true,
            y_pred,
            average="weighted"
        )
    )

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1
    }


def print_report(
        y_true,
        y_pred
):
    """
    Print full classification report.
    """

    print(
        classification_report(
            y_true,
            y_pred
        )
    )