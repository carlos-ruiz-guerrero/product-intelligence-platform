CREATE TABLE IF NOT EXISTS model_metrics(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    model_name TEXT,
    accuracy REAL,
    precision REAL,
    recall REAL,
    f1_score REAL
);