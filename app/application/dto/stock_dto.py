from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class CreateStockDTO:
    stock: str
    date: date
    close_price: float | None = None


@dataclass(frozen=True)
class UpdateStockDTO:
    stock: str
    date: date
    close_price: float
