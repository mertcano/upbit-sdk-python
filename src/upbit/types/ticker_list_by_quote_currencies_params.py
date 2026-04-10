
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["TickerListByQuoteCurrenciesParams"]


class TickerListByQuoteCurrenciesParams(TypedDict, total=False):
    quote_currencies: Required[str]
    """
    List of quote currencies to query. For multiple markets, use comma-separated
    format.

    [Example] SGD,BTC
    """
