from datetime import date

from pydantic import BaseModel, Field


class StockCreateRequest(BaseModel):
    stock: str = Field(..., min_length=1, max_length=20, examples=["AAPL"])
    date: date
    close_price: float | None = Field(default=None, ge=0)


class StockUpdateRequest(BaseModel):
    stock: str = Field(..., min_length=1, max_length=20, examples=["MSFT"])
    date: date
    close_price: float = Field(..., ge=0)


class StockResponse(BaseModel):
    id: int
    stock: str
    date: date
    close_price: float

    model_config = {"from_attributes": True}
