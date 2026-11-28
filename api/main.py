from fastapi import FastAPI

from api.routes.predict import (
    router as predict_router
)

app = FastAPI(
    title="Product Intelligence API",
    version="1.0.0"
)

app.include_router(
    predict_router
)


@app.get("/")
def root():

    return {
        "message":
        "Product Intelligence API"
    }