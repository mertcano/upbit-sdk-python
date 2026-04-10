
from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["WithdrawListParams"]


class WithdrawListParams(TypedDict, total=False):
    currency: str
    """Currency code filter. If not specified, all currencies are returned."""

    from_: Annotated[str, PropertyInfo(alias="from")]
    """
    Cursor for pagination. Enter a "uuid" from the response to retrieve "limit"
    withdrawals after that timestamp.
    """

    limit: int
    """Number of results per request (default: 100, max: 100)."""

    order_by: Literal["asc", "desc"]
    """Sort order. "desc" (newest first) or "asc" (oldest first). Default is "desc"."""

    page: int
    """Page number for pagination. Default is 1."""

    state: Literal["WAITING", "PROCESSING", "DONE", "FAILED", "CANCELLED", "REJECTED"]
    """Withdrawal state filter.

    - `WAITING`: Waiting
    - `PROCESSING`: Processing
    - `DONE`: Completed
    - `FAILED`: Failed
    - `CANCELLED`: Cancelled
    - `REJECTED`: Rejected
    """

    to: str
    """
    Cursor for pagination. Enter a "uuid" from the response to retrieve "limit"
    withdrawals before that timestamp.
    """

    txids: SequenceNotStr[str]
    """List of transaction IDs to query.

    Maximum 100. Cannot be used together with uuids.

    [Example] txids[]=txid1&txids[]=txid2
    """

    uuids: SequenceNotStr[str]
    """List of UUIDs to query. Maximum 100. Cannot be used together with txids.

    [Example] uuids[]=uuid1&uuids[]=uuid2
    """
