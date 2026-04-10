
from typing import Union
from typing_extensions import TypeAlias

from .._models import BaseModel
from .deposit_address import DepositAddress

__all__ = ["DepositCreateCoinAddressResponse", "GenerateCoinAddressResponse"]


class GenerateCoinAddressResponse(BaseModel):
    message: str
    """Message about the deposit address creation request."""

    success: bool
    """Whether the deposit address creation request was accepted."""


DepositCreateCoinAddressResponse: TypeAlias = Union[DepositAddress, GenerateCoinAddressResponse]
