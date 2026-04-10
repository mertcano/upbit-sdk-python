
from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["OrderRetrieveChanceResponse", "AskAccount", "BidAccount", "Market", "MarketAsk", "MarketBid"]


class AskAccount(BaseModel):
    """Base asset account information."""

    avg_buy_price: str
    """Average buy price of the asset."""

    avg_buy_price_modified: bool
    """Indicates whether the average buy price has been modified."""

    balance: str
    """Available amount or volume for orders."""

    currency: str
    """Currency code to be queried."""

    locked: str
    """Amount or quantity locked by pending orders or withdrawals."""

    unit_currency: Optional[str] = None
    """Currency unit used as the basis for avg_buy_price."""


class BidAccount(BaseModel):
    """Quote asset account information."""

    avg_buy_price: str
    """Average buy price of the asset."""

    avg_buy_price_modified: bool
    """Indicates whether the average buy price has been modified."""

    balance: str
    """Available amount or volume for orders."""

    currency: str
    """Currency code to be queried."""

    locked: str
    """Amount or quantity locked by pending orders or withdrawals."""

    unit_currency: Optional[str] = None
    """Currency unit used as the basis for avg_buy_price."""


class MarketAsk(BaseModel):
    """Sell order constraints."""

    currency: str
    """Currency of the asset being sold.

    [Example] "BTC", "ETH"
    """

    min_total: str
    """Minimum order amount for sell orders (in quote currency)."""


class MarketBid(BaseModel):
    """Buy order constraints."""

    currency: str
    """Quote currency used to purchase digital assets (SGD, BTC, USDT)."""

    min_total: str
    """Minimum order amount for buy orders (in quote currency)."""


class Market(BaseModel):
    id: str
    """Trading pair code."""

    ask: MarketAsk
    """Sell order constraints."""

    ask_types: List[str]
    """Supported sell order types.

    [Example] ["market", "limit", "best_fok", ...]
    """

    bid: MarketBid
    """Buy order constraints."""

    bid_types: List[str]
    """Supported buy order types.

    [Example] ["limit", "price", "best_fok", ...]
    """

    max_total: str
    """Maximum order amount."""

    name: str
    """Trading pair name (base asset / quote currency)."""

    order_sides: List[str]
    """Supported order sides."""

    state: Literal["active"]
    """Market operation state."""


class OrderRetrieveChanceResponse(BaseModel):
    ask_account: AskAccount
    """Base asset account information."""

    ask_fee: str
    """Fee rate applied when placing a sell order."""

    bid_account: BidAccount
    """Quote asset account information."""

    bid_fee: str
    """Fee rate applied when placing a buy order."""

    maker_ask_fee: str
    """Maker fee rate for sell orders."""

    maker_bid_fee: str
    """Maker fee rate for buy orders."""

    market: Market
