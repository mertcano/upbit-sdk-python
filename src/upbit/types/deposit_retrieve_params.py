
from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["DepositRetrieveParams"]


class DepositRetrieveParams(TypedDict, total=False):
    currency: str
    """Currency code filter."""

    txid: str
    """Transaction ID of the deposit to query.

    If neither uuid nor txid is provided, the latest deposit is returned.
    """

    uuid: str
    """UUID of the deposit to query.

    If neither uuid nor txid is provided, the latest deposit is returned.
    """
