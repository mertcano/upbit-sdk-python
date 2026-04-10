
from typing import List
from typing_extensions import TypeAlias

from .candle import Candle

__all__ = ["CandleListMinutesResponse"]

CandleListMinutesResponse: TypeAlias = List[Candle]
