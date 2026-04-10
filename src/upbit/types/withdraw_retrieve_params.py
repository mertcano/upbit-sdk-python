
from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["WithdrawRetrieveParams"]


class WithdrawRetrieveParams(TypedDict, total=False):
    currency: str
    """Currency code filter. If not specified, the latest withdrawal is returned."""

    txid: str
    """Transaction ID of the withdrawal to query.

    If neither uuid nor txid is provided, the latest withdrawal is returned.
    """

    uuid: str
    """UUID of the withdrawal to query.

    If neither uuid nor txid is provided, the latest withdrawal is returned.
    """
