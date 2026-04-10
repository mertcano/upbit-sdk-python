
from typing import List, Optional
from typing_extensions import Literal, TypeAlias

from .._models import BaseModel

__all__ = ["WalletStatusListResponse", "WalletStatusListResponseItem"]


class WalletStatusListResponseItem(BaseModel):
    block_elapsed_minutes: int
    """Minutes elapsed since the last block update. May return null."""

    currency: str
    """Currency code to be queried."""

    net_type: str
    """Deposit/withdrawal network type.

    Blockchain network identifier used by Upbit.

    [Example] "ETH", "TRX", "SOL"
    """

    network_name: str
    """Deposit/withdrawal network name displayed to users.

    [Example] "Ethereum", "Bitcoin", "Tron", "Solana"
    """

    wallet_state: Literal["working", "withdraw_only", "deposit_only", "paused", "unsupported"]
    """Deposit/withdrawal status.

    - `working`: Both available
    - `withdraw_only`: Withdrawal only
    - `deposit_only`: Deposit only
    - `paused`: Both suspended
    - `unsupported`: Not supported
    """

    block_height: Optional[int] = None
    """Current confirmed block height. May return null."""

    block_state: Optional[Literal["normal", "delayed", "inactive"]] = None
    """Blockchain network state.

    May return null depending on wallet or exchange status.

    - `normal`: Normal
    - `delayed`: Delayed
    - `inactive`: Inactive
    """

    block_updated_at: Optional[str] = None
    """Timestamp when the block height was last updated (UTC). May return null.

    [Format] yyyy-MM-dd'T'HH:mm:sss+00:00
    """


WalletStatusListResponse: TypeAlias = List[WalletStatusListResponseItem]
