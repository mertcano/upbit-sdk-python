
from typing import List
from typing_extensions import TypeAlias

from .deposit_address import DepositAddress

__all__ = ["DepositListCoinAddressesResponse"]

DepositListCoinAddressesResponse: TypeAlias = List[DepositAddress]
