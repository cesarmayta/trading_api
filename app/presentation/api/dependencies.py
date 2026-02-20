from fastapi import Depends
from sqlalchemy.orm import Session

from app.infrastructure.database.session import get_db
from app.infrastructure.external.yahoo_finance_provider import YahooFinanceProvider
from app.infrastructure.repositories.sqlalchemy_stock_repository import SQLAlchemyStockRepository


def get_stock_repository(db: Session = Depends(get_db)) -> SQLAlchemyStockRepository:
    return SQLAlchemyStockRepository(db)


def get_market_data_provider() -> YahooFinanceProvider:
    return YahooFinanceProvider()
