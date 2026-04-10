
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["DepositRetrieveChanceParams"]


class DepositRetrieveChanceParams(TypedDict, total=False):
    currency: Required[str]
    """Currency code to query deposit availability for."""

    net_type: Required[str]
    """Blockchain network identifier for digital asset deposit.

    Used to filter by network.
    """
