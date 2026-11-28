from pydantic import BaseModel


class CategoryPredictionResponse(
    BaseModel
):
    category: str
    confidence: float