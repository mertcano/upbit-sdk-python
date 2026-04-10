
from typing import Optional

from .._models import BaseModel

__all__ = ["DepositRetrieveChanceResponse"]


class DepositRetrieveChanceResponse(BaseModel):
    currency: str
    """Currency code to be queried."""

    decimal_precision: int
    """Decimal precision applied to deposits."""

    deposit_impossible_reason: str
    """Reason why deposits are not possible.

    ※ Provided when "is_deposit_possible" is "false".
    """

    is_deposit_possible: bool
    """Whether deposits are currently possible."""

    minimum_deposit_amount: str
    """Minimum deposit amount."""

    minimum_deposit_confirmations: int
    """
    Minimum number of blockchain confirmations required for the deposit to be
    credited.
    """

    net_type: Optional[str] = None
    """Deposit network type.

    Blockchain network identifier used by Upbit.

    [Example] ETH, TRX, SOL
    """
