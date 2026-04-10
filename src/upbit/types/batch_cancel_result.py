
from typing import List, Optional

from .._models import BaseModel

__all__ = ["BatchCancelResult", "Failed", "FailedOrder", "Success", "SuccessOrder"]


class FailedOrder(BaseModel):
    market: str
    """Trading pair code."""

    uuid: str
    """Unique identifier of the order."""

    identifier: Optional[str] = None
    """Client-assigned order identifier.

    - Only available for orders created after October 18, 2024.
    """


class Failed(BaseModel):
    """Information about orders that failed to cancel."""

    count: int
    """Number of orders that failed to cancel."""

    orders: List[FailedOrder]
    """List of orders that failed to cancel."""


class SuccessOrder(BaseModel):
    market: str
    """Trading pair code."""

    uuid: str
    """Unique identifier of the order."""

    identifier: Optional[str] = None
    """Client-assigned order identifier.

    - Only available for orders created after October 18, 2024.
    """


class Success(BaseModel):
    """Information about successfully cancelled orders."""

    count: int
    """Number of successfully cancelled orders."""

    orders: List[SuccessOrder]
    """List of successfully cancelled orders."""


class BatchCancelResult(BaseModel):
    failed: Failed
    """Information about orders that failed to cancel."""

    success: Success
    """Information about successfully cancelled orders."""
