
from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["WithdrawRetrieveChanceResponse", "Account", "Currency", "MemberLevel", "WithdrawLimit"]


class Account(BaseModel):
    """Asset balance information."""

    avg_buy_price: str
    """Average buy price of the asset."""

    avg_buy_price_modified: bool
    """Indicates whether the average buy price has been modified."""

    balance: str
    """Available amount or volume for orders."""

    currency: str
    """Currency code to be queried."""

    locked: str
    """Amount or quantity locked by pending orders or withdrawals."""

    unit_currency: str
    """Currency unit used as the basis for avg_buy_price."""


class Currency(BaseModel):
    """Currency information."""

    code: str
    """Currency code."""

    is_coin: bool
    """Whether this is a digital asset."""

    wallet_state: Literal["working", "unsupported"]
    """Whether deposit/withdrawal has been supported for this asset.

    - `working`: Has been supported
    - `unsupported`: Never supported
    """

    wallet_support: List[str]
    """Current deposit/withdrawal availability.

    'deposit' if deposits are available, 'withdraw' if withdrawals are available.
    Empty list means neither is available.
    """

    withdraw_fee: str
    """Withdrawal fee."""


class MemberLevel(BaseModel):
    """User security level information."""

    bank_account_verified: bool
    """Whether bank account is verified."""

    email_verified: bool
    """Whether email is verified."""

    fee_level: int
    """Fee level."""

    identity_auth_verified: bool
    """Whether identity is verified."""

    locked: bool
    """Whether the account is locked."""

    security_level: int
    """Security level."""

    two_factor_auth_verified: bool
    """Whether two-factor authentication is enabled."""

    wallet_locked: bool
    """Whether the wallet (withdrawal) is locked."""


class WithdrawLimit(BaseModel):
    """Withdrawal limit information."""

    currency: str
    """Currency code to be queried."""

    fiat_currency: str
    """Reference fiat currency."""

    remaining_daily_fiat: str
    """Integrated remaining daily withdrawal limit (in fiat currency)."""

    can_withdraw: Optional[bool] = None
    """Whether withdrawal is currently supported.

    - To check current availability, refer to currency.wallet_support for the
      'withdraw' value.
    """

    fixed: Optional[int] = None
    """Decimal precision for withdrawal amount/volume."""

    minimum: Optional[str] = None
    """Minimum withdrawal amount or volume."""

    withdraw_delayed_fiat: Optional[str] = None
    """Amount restricted due to the withdrawal delay policy."""


class WithdrawRetrieveChanceResponse(BaseModel):
    account: Account
    """Asset balance information."""

    currency: Currency
    """Currency information."""

    member_level: MemberLevel
    """User security level information."""

    withdraw_limit: WithdrawLimit
    """Withdrawal limit information."""
