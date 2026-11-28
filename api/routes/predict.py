from fastapi import APIRouter

from api.schemas.request_models import (
    CategoryPredictionRequest
)

from api.schemas.response_models import (
    CategoryPredictionResponse
)

from src.classification.predict import (
    predict_category
)

router = APIRouter()


@router.post(
    "/predict-category",
    response_model=CategoryPredictionResponse
)
def predict(
        request:
        CategoryPredictionRequest
):

    result = predict_category(
        request.title
    )

    return result