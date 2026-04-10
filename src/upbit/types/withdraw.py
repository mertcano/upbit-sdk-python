
from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["Withdraw"]


class Withdraw(BaseModel):
    amount: str
    """Amount of the asset to withdraw."""

    created_at: str
    """Timestamp when the withdrawal was created."""

    currency: str
    """Currency code to be queried."""

    fee: str
    """Withdrawal fee."""

    is_cancelable: Optional[bool] = None
    """Whether the withdrawal can be cancelled."""

    net_type: Optional[str] = None
    """Withdrawal network type.

    Blockchain network identifier used by Upbit.

    [Example] "ETH", "TRX", "SOL"
    """

    state: Literal["WAITING", "PROCESSING", "DONE", "FAILED", "CANCELLED", "REJECTED"]
    """Withdrawal processing state.

    - `WAITING`: Waiting
    - `PROCESSING`: Processing
    - `DONE`: Completed
    - `FAILED`: Failed
    - `CANCELLED`: Cancelled
    - `REJECTED`: Rejected
    """

    transaction_type: Literal["default", "internal"]
    """Withdrawal transaction type.

    - `default`: Standard withdrawal
    - `internal`: Internal (instant) withdrawal
    """

    txid: Optional[str] = None
    """Transaction ID."""

    type: str
    """Transaction type."""

    uuid: str
    """Unique identifier of the withdrawal."""

    done_at: Optional[str] = None
    """Timestamp when the withdrawal was completed. Returns null if not yet completed."""
