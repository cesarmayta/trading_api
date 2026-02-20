from fastapi import FastAPI

from app.presentation.api.stock_router import router as stock_router

app = FastAPI(
    title="Stock Market API",
    version="1.0.0",
    description="API REST con Clean Architecture para gestionar stocks y consultar precios desde Yahoo Finance.",
)

app.include_router(stock_router, prefix="/api/v1")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
