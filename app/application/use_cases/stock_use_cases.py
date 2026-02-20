from app.application.dto.stock_dto import CreateStockDTO, UpdateStockDTO
from app.domain.entities.stock import Stock
from app.domain.repositories.stock_repository import MarketDataProvider, StockRepository


class CreateStockUseCase:
    def __init__(self, repository: StockRepository, market_data_provider: MarketDataProvider):
        self._repository = repository
        self._market_data_provider = market_data_provider

    def execute(self, dto: CreateStockDTO) -> Stock:
        close_price = dto.close_price
        if close_price is None:
            close_price = self._market_data_provider.get_close_price(dto.stock, dto.date)

        new_stock = Stock(id=None, stock=dto.stock.upper(), date=dto.date, close_price=close_price)
        return self._repository.create(new_stock)


class GetStockUseCase:
    def __init__(self, repository: StockRepository):
        self._repository = repository

    def execute(self, stock_id: int) -> Stock | None:
        return self._repository.get_by_id(stock_id)


class ListStocksUseCase:
    def __init__(self, repository: StockRepository):
        self._repository = repository

    def execute(self) -> list[Stock]:
        return self._repository.list_all()


class UpdateStockUseCase:
    def __init__(self, repository: StockRepository):
        self._repository = repository

    def execute(self, stock_id: int, dto: UpdateStockDTO) -> Stock | None:
        updated = Stock(
            id=stock_id,
            stock=dto.stock.upper(),
            date=dto.date,
            close_price=dto.close_price,
        )
        return self._repository.update(stock_id, updated)


class DeleteStockUseCase:
    def __init__(self, repository: StockRepository):
        self._repository = repository

    def execute(self, stock_id: int) -> bool:
        return self._repository.delete(stock_id)
