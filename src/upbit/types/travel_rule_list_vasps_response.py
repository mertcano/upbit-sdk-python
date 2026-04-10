
from typing import List
from typing_extensions import TypeAlias

from .._models import BaseModel

__all__ = ["TravelRuleListVaspsResponse", "TravelRuleListVaspsResponseItem"]


class TravelRuleListVaspsResponseItem(BaseModel):
    depositable: bool
    """Indicates whether deposits are available from the VASP."""

    vasp_name: str
    """Exchange name. Name of the VASP (Virtual Asset Service Provider)."""

    vasp_uuid: str
    """
    Unique identifier (UUID) of the exchange. Uniquely assigned VASP identifier for
    the transfer.
    """

    withdrawable: bool
    """Indicates whether withdrawals are available to the VASP."""


TravelRuleListVaspsResponse: TypeAlias = List[TravelRuleListVaspsResponseItem]
