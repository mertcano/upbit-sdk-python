
from .candle import Candle

__all__ = ["CandlePeriod"]


class CandlePeriod(Candle):
    first_day_of_period: str
    """Start date of candle aggregation period (yyyy-MM-dd)."""
