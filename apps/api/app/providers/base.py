from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from typing import Protocol

@dataclass(frozen=True)
class Candle:
    symbol: str
    session: date
    open: Decimal
    high: Decimal
    low: Decimal
    close: Decimal
    volume: int
    source: str
    observed_at: str

class MarketDataProvider(Protocol):
    name: str
    async def history(self, symbol: str, start: date, end: date) -> list[Candle]: ...
