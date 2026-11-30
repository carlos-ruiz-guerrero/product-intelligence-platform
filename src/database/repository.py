from src.database.connection import (
    get_connection
)


def insert_model_metrics(
        model_name,
        accuracy,
        precision,
        recall,
        f1_score,
        training_samples
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO model_metrics (
            model_name,
            accuracy,
            precision,
            recall,
            f1_score,
            training_samples
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            model_name,
            accuracy,
            precision,
            recall,
            f1_score,
            training_samples
        )
    )

    conn.commit()
    conn.close()