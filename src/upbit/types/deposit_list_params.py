
from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["DepositListParams"]


class DepositListParams(TypedDict, total=False):
    currency: str
    """Currency code filter. If not specified, the latest deposits are returned."""

    from_: Annotated[str, PropertyInfo(alias="from")]
    """
    Cursor for pagination. Enter a "uuid" from the response to retrieve "limit"
    deposits after that timestamp.
    """

    limit: int
    """Number of results per request (default: 100, max: 100)."""

    order_by: Literal["asc", "desc"]
    """Sort order. "desc" (newest first) or "asc" (oldest first). Default is "desc"."""

    page: int
    """Page number for pagination. Default is 1."""

    state: Literal["PROCESSING", "ACCEPTED", "CANCELLED", "REJECTED", "TRAVEL_RULE_SUSPECTED", "REFUNDING", "REFUNDED"]
    """Deposit state filter.

    - `PROCESSING`: Processing
    - `ACCEPTED`: Completed
    - `CANCELLED`: Cancelled
    - `REJECTED`: Rejected
    - `TRAVEL_RULE_SUSPECTED`: Pending Travel Rule verification
    - `REFUNDING`: Refund in progress
    - `REFUNDED`: Refunded
    """

    to: str
    """
    Cursor for pagination. Enter a "uuid" from the response to retrieve "limit"
    deposits before that timestamp.
    """

    txids: SequenceNotStr[str]
    """List of transaction IDs to query.

    [Example] txids[]=txid1&txids[]=txid2
    """

    uuids: SequenceNotStr[str]
    """List of UUIDs to query.

    [Example] uuids[]=uuid1&uuids[]=uuid2
    """
