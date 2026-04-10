
from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["Deposit"]


class Deposit(BaseModel):
    amount: str
    """Deposit amount."""

    created_at: str
    """Timestamp when the deposit was requested.

    [Format] yyyy-MM-ddTHH:mm:ss+00:00
    """

    currency: str
    """Currency code of the deposit."""

    done_at: Optional[str] = None
    """Timestamp when the deposit was completed.

    [Format] yyyy-MM-ddTHH:mm:ss+00:00
    """

    fee: str
    """Deposit fee."""

    state: Literal["PROCESSING", "ACCEPTED", "CANCELLED", "REJECTED", "TRAVEL_RULE_SUSPECTED", "REFUNDING", "REFUNDED"]
    """Deposit status.

    - `PROCESSING`: Deposit in progress (digital asset only)
    - `ACCEPTED`: Completed
    - `CANCELLED`: Cancelled
    - `REJECTED`: Rejected
    - `TRAVEL_RULE_SUSPECTED`: Awaiting additional Travel Rule verification (digital
      assets only)
    - `REFUNDING`: Refund in progress
    - `REFUNDED`: Refunded (digital asset only)
    """

    transaction_type: Literal["default", "internal"]
    """Deposit transaction type.

    - `default`: Standard deposit
    - `internal`: Internal deposit (between Upbit accounts)
    """

    txid: str
    """Deposit transaction ID."""

    type: str
    """Transaction type."""

    uuid: str
    """Unique identifier (UUID) of the deposit."""

    net_type: Optional[str] = None
    """Deposit network type. Returns null for fiat (KRW) deposits.

    [Example] ETH, TRX, SOL
    """
