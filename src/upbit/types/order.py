
from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["Order", "Trade"]


class Trade(BaseModel):
    created_at: Optional[str] = None
    """Timestamp of the trade."""

    funds: Optional[str] = None
    """Trade funds (price × volume)."""

    market: Optional[str] = None
    """Trading pair code."""

    price: Optional[str] = None
    """Trade price."""

    side: Optional[str] = None
    """Order side of the trade."""

    trend: Optional[str] = None
    """Price trend of the trade."""

    uuid: Optional[str] = None
    """Unique identifier of the trade."""

    volume: Optional[str] = None
    """Trade volume."""


class Order(BaseModel):
    created_at: str
    """Timestamp when the order was created.

    [Format] yyyy-MM-ddTHH:mm:ss+00:00
    """

    executed_volume: str
    """Executed volume."""

    locked: str
    """Amount locked for this order."""

    market: str
    """Trading pair code."""

    ord_type: Literal["limit", "price", "market", "best"]
    """Order type."""

    paid_fee: str
    """Fee paid so far."""

    prevented_locked: str
    """Asset unlocked due to Self-Match Prevention cancellation.

    - For buy orders: cancelled amount
    - For sell orders: cancelled volume
    """

    prevented_volume: str
    """Volume cancelled due to Self-Match Prevention."""

    remaining_fee: str
    """Remaining fee."""

    remaining_volume: str
    """Remaining volume after execution."""

    reserved_fee: str
    """Fee reserved for this order."""

    side: Literal["ask", "bid"]
    """Order direction (ask=sell, bid=buy)."""

    state: Literal["wait", "watch", "done", "cancel"]
    """Order state.

    - `wait`: Pending execution
    - `watch`: Waiting for reservation order
    - `done`: Fully executed
    - `cancel`: Cancelled
    """

    trades_count: int
    """Number of trades executed for this order."""

    uuid: str
    """Unique identifier of the order."""

    identifier: Optional[str] = None
    """Client-assigned order identifier specified at order creation.

    - The identifier field is only available for orders created after October
      18, 2024.
    """

    price: Optional[str] = None
    """Order price or total amount. For limit orders, this is the unit price.

    For market buy orders, this is the total buy amount.
    """

    smp_type: Optional[Literal["reduce", "cancel_maker", "cancel_taker"]] = None
    """Self-Match Prevention (SMP) mode."""

    time_in_force: Optional[Literal["fok", "ioc", "post_only"]] = None
    """Time in force condition."""

    trades: Optional[List[Trade]] = None
    """List of trades executed for this order (returned in individual order query)."""

    volume: Optional[str] = None
    """Requested order volume."""
