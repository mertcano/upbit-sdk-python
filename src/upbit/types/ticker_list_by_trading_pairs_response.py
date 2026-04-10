
from typing import List
from typing_extensions import TypeAlias

from .ticker import Ticker

__all__ = ["TickerListByTradingPairsResponse"]

TickerListByTradingPairsResponse: TypeAlias = List[Ticker]
