
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["TravelRuleVerifyDepositByUuidParams"]


class TravelRuleVerifyDepositByUuidParams(TypedDict, total=False):
    deposit_uuid: Required[str]
    """Unique identifier (UUID) for the deposit to verify."""

    vasp_uuid: Required[str]
    """
    Unique identifier (UUID) of the counterparty exchange from which the asset was
    withdrawn.
    """
