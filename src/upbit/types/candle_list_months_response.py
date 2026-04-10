
from typing import List
from typing_extensions import TypeAlias

from .candle_period import CandlePeriod

__all__ = ["CandleListMonthsResponse"]

CandleListMonthsResponse: TypeAlias = List[CandlePeriod]
