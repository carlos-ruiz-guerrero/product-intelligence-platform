import sqlite3

from src.config import (
    DATABASE_DIR
)

DB_PATH = (
    DATABASE_DIR /
    "product_intelligence.db"
)


def get_connection():

    return sqlite3.connect(
        DB_PATH
    )