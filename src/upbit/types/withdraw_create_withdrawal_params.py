
from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Required, TypedDict

__all__ = ["WithdrawCreateWithdrawalParams"]


class WithdrawCreateWithdrawalParams(TypedDict, total=False):
    address: Required[str]
    """Recipient address for digital asset withdrawal.

    Only addresses registered in the allowed withdrawal address list can be used.
    """

    amount: Required[str]
    """Amount of the asset to withdraw.

    Must be a numeric string.
    """

    currency: Required[str]
    """Currency code of the digital asset to withdraw."""

    net_type: Required[str]
    """
    Check the allowed withdrawal addresses API response to find the available
    "net_type" value for each address.
    """

    secondary_address: Optional[str]
    """
    Secondary withdrawal address (Destination Tag, Memo, or Message). If the
    recipient address includes a secondary address, this field must be included.
    """

    transaction_type: Literal["default", "internal"]
    """Withdrawal transaction type.

    - `default`: Standard withdrawal
    - `internal`: Internal (instant) withdrawal
    """
