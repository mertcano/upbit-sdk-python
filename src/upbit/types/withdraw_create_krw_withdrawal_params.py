
from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["WithdrawCreateKrwWithdrawalParams"]


class WithdrawCreateKrwWithdrawalParams(TypedDict, total=False):
    amount: Required[str]
    """KRW amount to withdraw.

    Must be a numeric string.
    """

    two_factor_type: Required[Literal["kakao", "naver", "hana"]]
    """Two-factor authentication method for KRW transactions.

    - `kakao`: Kakao authentication
    - `naver`: Naver authentication
    - `hana`: Hana certificate authentication
    """
