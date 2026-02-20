from fastapi import APIRouter, Depends, HTTPException, status

from app.application.dto.stock_dto import CreateStockDTO, UpdateStockDTO
from app.application.use_cases.stock_use_cases import (
    CreateStockUseCase,
    DeleteStockUseCase,
    GetStockUseCase,
    ListStocksUseCase,
    UpdateStockUseCase,
)
from app.infrastructure.external.yahoo_finance_provider import YahooFinanceProvider
from app.infrastructure.repositories.sqlalchemy_stock_repository import SQLAlchemyStockRepository
from app.presentation.api.dependencies import get_market_data_provider, get_stock_repository
from app.presentation.schemas.stock_schema import (
    StockCreateRequest,
    StockResponse,
    StockUpdateRequest,
)

router = APIRouter(prefix="/stocks", tags=["stocks"])


@router.post("", response_model=StockResponse, status_code=status.HTTP_201_CREATED)
def create_stock(
    payload: StockCreateRequest,
    repository: SQLAlchemyStockRepository = Depends(get_stock_repository),
    market_data_provider: YahooFinanceProvider = Depends(get_market_data_provider),
) -> StockResponse:
    use_case = CreateStockUseCase(repository, market_data_provider)
    try:
        stock = use_case.execute(
            CreateStockDTO(stock=payload.stock, date=payload.date, close_price=payload.close_price)
        )
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc

    return StockResponse.model_validate(stock)


@router.get("/{stock_id}", response_model=StockResponse)
def get_stock(
    stock_id: int,
    repository: SQLAlchemyStockRepository = Depends(get_stock_repository),
) -> StockResponse:
    use_case = GetStockUseCase(repository)
    stock = use_case.execute(stock_id)
    if stock is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Stock no encontrado")
    return StockResponse.model_validate(stock)


@router.get("", response_model=list[StockResponse])
def list_stocks(
    repository: SQLAlchemyStockRepository = Depends(get_stock_repository),
) -> list[StockResponse]:
    use_case = ListStocksUseCase(repository)
    stocks = use_case.execute()
    return [StockResponse.model_validate(stock) for stock in stocks]


@router.put("/{stock_id}", response_model=StockResponse)
def update_stock(
    stock_id: int,
    payload: StockUpdateRequest,
    repository: SQLAlchemyStockRepository = Depends(get_stock_repository),
) -> StockResponse:
    use_case = UpdateStockUseCase(repository)
    updated = use_case.execute(
        stock_id,
        UpdateStockDTO(stock=payload.stock, date=payload.date, close_price=payload.close_price),
    )
    if updated is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Stock no encontrado")

    return StockResponse.model_validate(updated)


@router.delete("/{stock_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_stock(
    stock_id: int,
    repository: SQLAlchemyStockRepository = Depends(get_stock_repository),
) -> None:
    use_case = DeleteStockUseCase(repository)
    deleted = use_case.execute(stock_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Stock no encontrado")
