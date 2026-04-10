
from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["DepositDepositKrwParams"]


class DepositDepositKrwParams(TypedDict, total=False):
    amount: Required[str]
    """KRW amount to deposit."""

    two_factor_type: Required[Literal["kakao", "naver", "hana"]]
    """Two-factor authentication method for KRW transactions.

    - `kakao`: Kakao authentication
    - `naver`: Naver authentication
    - `hana`: Hana certificate authentication
    """
