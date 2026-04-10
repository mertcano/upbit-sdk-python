
from typing import List
from typing_extensions import TypeAlias

from .ticker import Ticker

__all__ = ["TickerListByQuoteCurrenciesResponse"]

TickerListByQuoteCurrenciesResponse: TypeAlias = List[Ticker]
