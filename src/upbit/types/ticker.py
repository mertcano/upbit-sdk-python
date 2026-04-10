
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["Ticker"]


class Ticker(BaseModel):
    acc_trade_price: str
    """Accumulated trade amount since UTC midnight."""

    acc_trade_price_24h: str
    """Accumulated trade amount over the past 24 hours."""

    acc_trade_volume: str
    """Accumulated trade volume since UTC midnight."""

    acc_trade_volume_24h: str
    """Accumulated trade volume over the past 24 hours."""

    change: Literal["EVEN", "RISE", "FALL"]
    """Price change status.

    - `EVEN`: No change
    - `RISE`: Price rose
    - `FALL`: Price fell
    """

    change_price: str
    """Absolute price change from previous day's closing price.

    Calculated as "trade_price" - "prev_closing_price".
    """

    change_rate: str
    """Absolute price change rate from previous day's closing price.

    Calculated as ("trade_price" - "prev_closing_price") / "prev_closing_price".
    """

    high_price: str
    """Highest trading price of the trading pair."""

    highest_52_week_date: str
    """Date of 52-week highest price.

    [Format] yyyy-MM-dd
    """

    highest_52_week_price: str
    """52-week highest price."""

    low_price: str
    """Lowest trading price of the trading pair."""

    lowest_52_week_date: str
    """Date of 52-week lowest price.

    [Format] yyyy-MM-dd
    """

    lowest_52_week_price: str
    """52-week lowest price."""

    market: str
    """Trading pair code."""

    opening_price: str
    """Opening price of the trading pair."""

    prev_closing_price: str
    """Previous day's closing price (UTC-based)."""

    signed_change_price: str
    """
    Signed price change from previous day's closing price. Calculated as
    "trade_price" - "prev_closing_price".

    - Positive(+): price rose
    - Negative(-): price fell
    """

    signed_change_rate: str
    """
    Signed price change rate from previous day's closing price. Calculated as
    ("trade_price" - "prev_closing_price") / "prev_closing_price".

    - Positive(+): price rose
    - Negative(-): price fell

    [Example] 0.015 = 1.5% increase
    """

    timestamp: int
    """Timestamp (ms) when the ticker information was recorded."""

    trade_date: str
    """Most recent trade date (UTC-based).

    [Format] yyyyMMdd
    """

    trade_date_kst: str
    """Most recent trade date (KST-based). Supported in KOREA only.

    [Format] yyyyMMdd
    """

    trade_price: str
    """Current (closing) price of the trading pair."""

    trade_time: str
    """Most recent trade time (UTC-based).

    [Format] HHmmss
    """

    trade_time_kst: str
    """Most recent trade time (KST-based). Supported in KOREA only.

    [Format] HHmmss
    """

    trade_timestamp: int
    """Milliseconds timestamp when the trade was executed."""

    trade_volume: str
    """Most recent trade volume."""
