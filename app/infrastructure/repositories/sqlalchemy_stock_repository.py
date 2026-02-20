from sqlalchemy.orm import Session

from app.domain.entities.stock import Stock
from app.domain.repositories.stock_repository import StockRepository
from app.infrastructure.database.models import StockModel


class SQLAlchemyStockRepository(StockRepository):
    def __init__(self, db: Session):
        self._db = db

    def create(self, stock: Stock) -> Stock:
        model = StockModel(stock=stock.stock, date=stock.date, close_price=stock.close_price)
        self._db.add(model)
        self._db.commit()
        self._db.refresh(model)
        return Stock(id=model.id, stock=model.stock, date=model.date, close_price=model.close_price)

    def get_by_id(self, stock_id: int) -> Stock | None:
        model = self._db.get(StockModel, stock_id)
        if model is None:
            return None
        return Stock(id=model.id, stock=model.stock, date=model.date, close_price=model.close_price)

    def list_all(self) -> list[Stock]:
        models = self._db.query(StockModel).order_by(StockModel.id.asc()).all()
        return [
            Stock(id=m.id, stock=m.stock, date=m.date, close_price=m.close_price)
            for m in models
        ]

    def update(self, stock_id: int, stock: Stock) -> Stock | None:
        model = self._db.get(StockModel, stock_id)
        if model is None:
            return None

        model.stock = stock.stock
        model.date = stock.date
        model.close_price = stock.close_price

        self._db.commit()
        self._db.refresh(model)
        return Stock(id=model.id, stock=model.stock, date=model.date, close_price=model.close_price)

    def delete(self, stock_id: int) -> bool:
        model = self._db.get(StockModel, stock_id)
        if model is None:
            return False

        self._db.delete(model)
        self._db.commit()
        return True
