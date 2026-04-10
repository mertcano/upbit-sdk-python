
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["OrderbookListInstrumentsParams"]


class OrderbookListInstrumentsParams(TypedDict, total=False):
    markets: Required[str]
    """List of trading pairs to query.

    For multiple pairs, use comma-separated format.
    """
