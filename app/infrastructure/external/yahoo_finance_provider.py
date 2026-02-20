from datetime import date, timedelta

import yfinance as yf

from app.domain.repositories.stock_repository import MarketDataProvider


class YahooFinanceProvider(MarketDataProvider):
    def get_close_price(self, ticker: str, price_date: date) -> float:
        # yfinance usa rango [start, end), por eso se suma un dia al end.
        start = price_date
        end = price_date + timedelta(days=1)

        data = yf.download(
            ticker,
            start=start.isoformat(),
            end=end.isoformat(),
            progress=False,
            auto_adjust=False,
        )

        if data.empty:
            raise ValueError(f"No hay datos de cierre para {ticker} en {price_date.isoformat()}")

        close_value = data["Close"].iloc[-1]
        return float(close_value)
