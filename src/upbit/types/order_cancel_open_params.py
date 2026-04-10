
from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["OrderCancelOpenParams"]


class OrderCancelOpenParams(TypedDict, total=False):
    cancel_side: Literal["bid", "ask", "all"]
    """Side filter. "all" (both), "ask" (sell only), "bid" (buy only)."""

    count: int
    """Maximum number of orders to cancel. Max 300, default 20."""

    excluded_pairs: str
    """Trading pair exclusion filter.

    Cancels all open orders except those for the specified pairs. Up to 20 pairs,
    comma-separated.

    [Example] excluded_pairs=KRW-BTC,KRW-ETH
    """

    order_by: Literal["asc", "desc"]
    """Sort order for determining which orders to cancel.

    "desc" (newest first) or "asc" (oldest first). Default is "desc".
    """

    pairs: str
    """Trading pair filter.

    Cancels open orders only for the specified pairs. Up to 20 pairs,
    comma-separated.

    [Example] pairs=KRW-BTC,KRW-ETH
    """

    quote_currencies: str
    """Quote currency filter (KRW, BTC, USDT).

    Cancels all open orders in markets with the specified quote currency.

    [Example] "KRW" cancels all open orders in the KRW market.
    """
