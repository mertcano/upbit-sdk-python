
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["VerificationResult"]


class VerificationResult(BaseModel):
    deposit_state: Literal[
        "PROCESSING", "ACCEPTED", "CANCELLED", "REJECTED", "TRAVEL_RULE_SUSPECTED", "REFUNDING", "REFUNDED"
    ]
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

    deposit_uuid: str
    """Unique identifier (UUID) for the deposit to verify."""

    verification_result: str
    """Result of the account verification process."""
