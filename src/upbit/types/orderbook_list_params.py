
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["OrderbookListParams"]


class OrderbookListParams(TypedDict, total=False):
    markets: Required[str]
    """List of trading pairs to query.

    For multiple pairs, use comma-separated format.
    """

    count: int
    """Number of orderbook entries to retrieve.

    Based on the best bid-ask pair, returns the specified number of pairs.
    Default: 30.
    """

    level: str
    """Orderbook aggregation level.

    Only supported for KRW markets. Groups ask/bid price and size by the specified
    unit. Provide as a numeric string. Use an integer string for units >= 1, or a
    double string for fractional units. Defaults to 0 if not specified.
    """
