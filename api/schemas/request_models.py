from pydantic import BaseModel


class CategoryPredictionRequest(
    BaseModel
):
    title: str