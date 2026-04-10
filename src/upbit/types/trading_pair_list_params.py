
from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["TradingPairListParams"]


class TradingPairListParams(TypedDict, total=False):
    is_details: bool
    """
    Whether to include detailed information in the query. If true, the response
    includes detail fields such as caution or warning designation. Default: false.
    """
