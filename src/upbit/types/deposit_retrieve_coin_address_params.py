
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["DepositRetrieveCoinAddressParams"]


class DepositRetrieveCoinAddressParams(TypedDict, total=False):
    currency: Required[str]
    """Currency code to query."""

    net_type: Required[str]
    """Blockchain network identifier.

    Used to filter by network.
    """
