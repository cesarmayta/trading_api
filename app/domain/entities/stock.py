from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Stock:
    id: int | None
    stock: str
    date: date
    close_price: float
