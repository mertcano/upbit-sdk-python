
from typing import List
from typing_extensions import TypeAlias

from .._models import BaseModel

__all__ = ["AccountListResponse", "AccountListResponseItem"]


class AccountListResponseItem(BaseModel):
    avg_buy_price: str
    """Average buy price of the asset."""

    avg_buy_price_modified: bool
    """Indicates whether the average buy price has been modified."""

    balance: str
    """
    Available amount or volume for orders. For digital assets, this represents the
    available quantity. For fiat currency, this represents the available amount.
    """

    currency: str
    """Currency code to be queried."""

    locked: str
    """Amount or quantity locked by pending orders or withdrawals."""

    unit_currency: str
    """Currency unit used as the basis for avg_buy_price."""


AccountListResponse: TypeAlias = List[AccountListResponseItem]
