from abc import ABC, abstractmethod
from datetime import date

from app.domain.entities.stock import Stock


class StockRepository(ABC):
    @abstractmethod
    def create(self, stock: Stock) -> Stock:
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, stock_id: int) -> Stock | None:
        raise NotImplementedError

    @abstractmethod
    def list_all(self) -> list[Stock]:
        raise NotImplementedError

    @abstractmethod
    def update(self, stock_id: int, stock: Stock) -> Stock | None:
        raise NotImplementedError

    @abstractmethod
    def delete(self, stock_id: int) -> bool:
        raise NotImplementedError


class MarketDataProvider(ABC):
    @abstractmethod
    def get_close_price(self, ticker: str, price_date: date) -> float:
        raise NotImplementedError
