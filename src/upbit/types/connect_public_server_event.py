
from typing import List, Union, Optional
from typing_extensions import Literal, Annotated, TypeAlias

from .._utils import PropertyInfo
from .._models import BaseModel

__all__ = [
    "ConnectPublicServerEvent",
    "Ticker",
    "TickerDelistingDate",
    "Trade",
    "Orderbook",
    "OrderbookOrderbookUnit",
    "WsCandleResponse",
]


class TickerDelistingDate(BaseModel):
    """Delisting date (only present when delisting is scheduled)"""

    day: Optional[int] = None

    month: Optional[int] = None

    year: Optional[int] = None


class Ticker(BaseModel):
    """Ticker stream message payload (current price)"""

    type: Literal["ticker"]
    """Data type"""

    acc_ask_volume: Optional[str] = None
    """Accumulated ask volume"""

    acc_bid_volume: Optional[str] = None
    """Accumulated bid volume"""

    acc_trade_price: Optional[str] = None
    """Accumulated trade value (since UTC 00:00)"""

    acc_trade_price_24h: Optional[str] = None
    """24-hour accumulated trade value"""

    acc_trade_volume: Optional[str] = None
    """Accumulated trade volume (since UTC 00:00)"""

    acc_trade_volume_24h: Optional[str] = None
    """24-hour accumulated trade volume"""

    ask_bid: Optional[Literal["ASK", "BID"]] = None
    """Ask/bid side"""

    change: Optional[Literal["RISE", "EVEN", "FALL"]] = None
    """Price change direction relative to previous close"""

    change_price: Optional[str] = None
    """Absolute price change from previous close"""

    change_rate: Optional[str] = None
    """Absolute change rate from previous close"""

    code: Optional[str] = None
    """Market code"""

    delisting_date: Optional[TickerDelistingDate] = None
    """Delisting date (only present when delisting is scheduled)"""

    high_price: Optional[str] = None
    """High price"""

    highest_52_week_date: Optional[str] = None
    """Date of 52-week high (yyyy-MM-dd)"""

    highest_52_week_price: Optional[str] = None
    """52-week high price"""

    low_price: Optional[str] = None
    """Low price"""

    lowest_52_week_date: Optional[str] = None
    """Date of 52-week low (yyyy-MM-dd)"""

    lowest_52_week_price: Optional[str] = None
    """52-week low price"""

    market_state: Optional[Literal["PREVIEW", "ACTIVE", "DELISTED"]] = None
    """Market trading status"""

    opening_price: Optional[str] = None
    """Opening price"""

    prev_closing_price: Optional[str] = None
    """Previous day closing price"""

    signed_change_price: Optional[str] = None
    """Signed price change from previous close"""

    signed_change_rate: Optional[str] = None
    """Signed change rate from previous close"""

    stream_type: Optional[Literal["SNAPSHOT", "REALTIME"]] = None
    """Stream type (snapshot or realtime)"""

    timestamp: Optional[int] = None
    """Timestamp (ms)"""

    trade_date: Optional[str] = None
    """Most recent trade date (UTC, yyyyMMdd)"""

    trade_price: Optional[str] = None
    """Current price (closing price)"""

    trade_time: Optional[str] = None
    """Most recent trade time (UTC, HHmmss)"""

    trade_timestamp: Optional[int] = None
    """Trade timestamp (ms)"""

    trade_volume: Optional[str] = None
    """Most recent trade volume"""


class Trade(BaseModel):
    """Trade stream message payload"""

    type: Literal["trade"]
    """Data type"""

    ask_bid: Optional[Literal["ASK", "BID"]] = None
    """Ask/bid side"""

    best_ask_price: Optional[str] = None
    """Best ask price"""

    best_ask_size: Optional[str] = None
    """Best ask quantity"""

    best_bid_price: Optional[str] = None
    """Best bid price"""

    best_bid_size: Optional[str] = None
    """Best bid quantity"""

    change: Optional[Literal["RISE", "EVEN", "FALL"]] = None
    """Price change direction relative to previous close"""

    change_price: Optional[str] = None
    """Absolute price change from previous close"""

    code: Optional[str] = None
    """Market code"""

    prev_closing_price: Optional[str] = None
    """Previous day closing price"""

    sequential_id: Optional[int] = None
    """Unique trade ID. Used to determine trade uniqueness; order is not guaranteed."""

    stream_type: Optional[Literal["SNAPSHOT", "REALTIME"]] = None
    """Stream type (snapshot or realtime)"""

    timestamp: Optional[int] = None
    """Timestamp (ms)"""

    trade_date: Optional[str] = None
    """Trade date (UTC, yyyy-MM-dd)"""

    trade_price: Optional[str] = None
    """Trade price"""

    trade_time: Optional[str] = None
    """Trade time (UTC, HH:mm:ss)"""

    trade_timestamp: Optional[int] = None
    """Trade timestamp (ms)"""

    trade_volume: Optional[str] = None
    """Trade volume"""


class OrderbookOrderbookUnit(BaseModel):
    """Orderbook unit entry"""

    ask_price: Optional[str] = None
    """Ask price"""

    ask_size: Optional[str] = None
    """Ask quantity"""

    bid_price: Optional[str] = None
    """Bid price"""

    bid_size: Optional[str] = None
    """Bid quantity"""


class Orderbook(BaseModel):
    """Orderbook stream message payload"""

    type: Literal["orderbook"]
    """Data type"""

    code: Optional[str] = None
    """Market code"""

    level: Optional[str] = None
    """Orderbook grouping unit. 0 means default unit. KRW markets only."""

    orderbook_units: Optional[List[OrderbookOrderbookUnit]] = None
    """List of orderbook units (default 30; adjustable via .count in codes)"""

    stream_type: Optional[Literal["SNAPSHOT", "REALTIME"]] = None
    """Stream type (snapshot or realtime)"""

    timestamp: Optional[int] = None
    """Timestamp (ms)"""

    total_ask_size: Optional[str] = None
    """Total ask quantity in orderbook"""

    total_bid_size: Optional[str] = None
    """Total bid quantity in orderbook"""


class WsCandleResponse(BaseModel):
    """Candle stream message payload"""

    type: Literal[
        "candle.1s",
        "candle.1m",
        "candle.3m",
        "candle.5m",
        "candle.10m",
        "candle.15m",
        "candle.30m",
        "candle.60m",
        "candle.240m",
    ]
    """Data type (candle.{interval}). Examples: candle.1s, candle.1m, candle.240m"""

    candle_acc_trade_price: Optional[str] = None
    """Accumulated trade value"""

    candle_acc_trade_volume: Optional[str] = None
    """Accumulated trade volume"""

    candle_date_time_kst: Optional[str] = None
    """Candle base time (KST, yyyy-MM-dd'T'HH:mm:ss)"""

    candle_date_time_utc: Optional[str] = None
    """Candle base time (UTC, yyyy-MM-dd'T'HH:mm:ss)"""

    code: Optional[str] = None
    """Market code"""

    high_price: Optional[str] = None
    """High price"""

    low_price: Optional[str] = None
    """Low price"""

    opening_price: Optional[str] = None
    """Opening price"""

    stream_type: Optional[Literal["SNAPSHOT", "REALTIME"]] = None
    """Stream type (snapshot or realtime)"""

    timestamp: Optional[int] = None
    """Timestamp (ms)"""

    trade_price: Optional[str] = None
    """Closing price (current price)"""


ConnectPublicServerEvent: TypeAlias = Annotated[
    Union[Ticker, Trade, Orderbook, WsCandleResponse], PropertyInfo(discriminator="type")
]
