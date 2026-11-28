import pandas as pd

from src.config import RAW_DATA_DIR
from src.data.cleaning import clean_text


DATASET_PATH = (
    RAW_DATA_DIR /
    "pricerunner_aggregate.csv"
)


def load_data(clean_titles: bool = True):

    df = pd.read_csv(DATASET_PATH)

    df.columns = df.columns.str.strip()

    if clean_titles:
        df["clean_title"] = (
            df["Product Title"]
            .astype(str)
            .apply(clean_text)
        )

    return df