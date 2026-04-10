
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["WithdrawRetrieveChanceParams"]


class WithdrawRetrieveChanceParams(TypedDict, total=False):
    currency: Required[str]
    """Currency code to query withdrawal availability for."""

    net_type: Required[str]
    """
    Blockchain network identifier for digital asset withdrawal. Required for digital
    assets.
    """
