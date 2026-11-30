import sqlite3

from src.config import (
    DATABASE_DIR
)


DB_PATH = (
    DATABASE_DIR /
    "product_intelligence.db"
)


def initialize_database():

    DATABASE_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    conn = sqlite3.connect(
        DB_PATH
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS model_metrics(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            model_name TEXT,
            accuracy REAL,
            precision REAL,
            recall REAL,
            f1_score REAL,
            training_samples INTEGER,
            created_at TIMESTAMP
                DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    conn.commit()
    conn.close()

    print(
        f"✅ Database created: {DB_PATH}"
    )


if __name__ == "__main__":
    initialize_database()