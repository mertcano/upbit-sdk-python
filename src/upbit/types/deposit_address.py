
from typing import Optional

from .._models import BaseModel

__all__ = ["DepositAddress"]


class DepositAddress(BaseModel):
    currency: str
    """Currency code for which the deposit address was created."""

    deposit_address: str
    """Deposit address."""

    net_type: Optional[str] = None
    """Deposit network type.

    Blockchain network identifier used by Upbit.

    [Example] ETH, TRX, SOL
    """

    secondary_address: Optional[str] = None
    """Secondary deposit address (Destination Tag, Memo, or Message)."""
