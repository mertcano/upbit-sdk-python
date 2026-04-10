
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["TickerListByTradingPairsParams"]


class TickerListByTradingPairsParams(TypedDict, total=False):
    markets: Required[str]
    """List of trading pairs to query.

    For multiple pairs, use comma-separated format.

    [Example] SGD-BTC,SGD-ETH
    """
