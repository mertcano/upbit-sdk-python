
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["WithdrawCancelWithdrawalParams"]


class WithdrawCancelWithdrawalParams(TypedDict, total=False):
    uuid: Required[str]
    """UUID of the withdrawal to cancel."""
