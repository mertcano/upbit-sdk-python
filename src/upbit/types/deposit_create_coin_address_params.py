
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["DepositCreateCoinAddressParams"]


class DepositCreateCoinAddressParams(TypedDict, total=False):
    currency: Required[str]
    """Currency code for which to create a deposit address."""

    net_type: Required[str]
    """Network type."""
