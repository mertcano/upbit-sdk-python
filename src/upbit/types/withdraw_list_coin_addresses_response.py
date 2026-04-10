
from typing import List, Optional
from typing_extensions import TypeAlias

from .._models import BaseModel

__all__ = ["WithdrawListCoinAddressesResponse", "WithdrawListCoinAddressesResponseItem"]


class WithdrawListCoinAddressesResponseItem(BaseModel):
    currency: str
    """Currency code of the digital asset to withdraw."""

    net_type: str
    """Withdrawal network type.

    Blockchain network identifier used by Upbit. The `net_type` parameter in
    withdrawal requests must match this value.

    [Example] "ETH", "TRX", "SOL"
    """

    network_name: str
    """Withdrawal network name displayed to users.

    [Example] "Ethereum", "Bitcoin", "Tron", "Solana"
    """

    withdraw_address: str
    """Recipient address for digital asset withdrawal.

    Only addresses registered in the allowed withdrawal address list can be used.
    """

    beneficiary_company_name: Optional[str] = None
    """Company name of the entity receiving the withdrawn assets."""

    beneficiary_name: Optional[str] = None
    """Name of the wallet owner.

    Name of the individual or corporate representative receiving the withdrawn
    assets. Returned only for exchange wallets; null for personal wallets.
    """

    beneficiary_type: Optional[str] = None
    """Account holder type.

    - `individual`: Personal wallet
    - `corporate`: Corporate wallet
    """

    exchange_name: Optional[str] = None
    """Name of the exchange where the withdrawal address is registered.

    [Example] "Binance", "Bybit"
    """

    secondary_address: Optional[str] = None
    """
    Secondary withdrawal address (Destination Tag, Memo, or Message). Some digital
    assets require a secondary address along with the primary address.
    """

    wallet_type: Optional[str] = None
    """Personal wallet type.

    [Example] "MetaMask"
    """


WithdrawListCoinAddressesResponse: TypeAlias = List[WithdrawListCoinAddressesResponseItem]
