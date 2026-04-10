
from .._models import BaseModel

__all__ = ["Candle"]


class Candle(BaseModel):
    candle_acc_trade_price: str
    """
    The total trade amount (in the quoted currency) accumulated during the candle
    period.
    """

    candle_acc_trade_volume: str
    """
    The total traded volume (in the base asset) accumulated during the candle
    period.
    """

    candle_date_time_kst: str
    """Start time of the candle period in KST. Supported in KOREA only.

    [Format]: yyyy-MM-dd'T'HH:mm:ss
    """

    candle_date_time_utc: str
    """Start time of the candle period in UTC.

    [Format]: yyyy-MM-dd'T'HH:mm:ss
    """

    high_price: str
    """The highest trading price, recorded during the candle period."""

    low_price: str
    """The lowest trading price. recorded during the candle period."""

    market: str
    """Trading pair code representing the market.

    [Example]: "SGD-BTC"
    """

    opening_price: str
    """
    The opening price of the candle, representing the first trading price during the
    candle period.
    """

    timestamp: int
    """The timestamp (in milliseconds) when the last tick of the candle was recorded."""

    trade_price: str
    """
    The closing price of the candle, representing the last trading price during the
    candle period.
    """
