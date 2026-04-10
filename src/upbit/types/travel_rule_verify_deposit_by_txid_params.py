
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["TravelRuleVerifyDepositByTxidParams"]


class TravelRuleVerifyDepositByTxidParams(TypedDict, total=False):
    currency: Required[str]
    """Currency code to be queried."""

    net_type: Required[str]
    """
    Blockchain network identifier for deposit/withdrawal of digital assets. Used as
    a filter parameter to specify the network.
    """

    txid: Required[str]
    """Transaction ID of the deposit to be verified."""

    vasp_uuid: Required[str]
    """
    Unique identifier (UUID) of the counterparty exchange from which the asset was
    withdrawn.
    """
