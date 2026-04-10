
from typing import List, Union, Optional
from typing_extensions import Literal, Annotated, TypeAlias

from .._utils import PropertyInfo
from .._models import BaseModel

__all__ = ["ConnectPrivateServerEvent", "MyOrder", "MyAsset", "MyAssetAsset"]


class MyOrder(BaseModel):
    """My order (MyOrder) stream message payload"""

    type: Literal["myOrder"]
    """Data type"""

    ask_bid: Optional[Literal["ASK", "BID"]] = None
    """Ask/bid side"""

    avg_price: Optional[str] = None
    """Average execution price"""

    code: Optional[str] = None
    """Market code"""

    executed_funds: Optional[str] = None
    """Executed trade value"""

    executed_volume: Optional[str] = None
    """Executed quantity"""

    identifier: Optional[str] = None
    """User-defined lookup value. Only provided for orders created after 2024-10-18."""

    is_maker: Optional[bool] = None
    """Whether the executed order is a maker order. Null when state is not trade."""

    locked: Optional[str] = None
    """Amount locked for this trade"""

    order_timestamp: Optional[int] = None
    """Order timestamp (ms)"""

    order_type: Optional[Literal["limit", "price", "market", "best"]] = None
    """Order type"""

    paid_fee: Optional[str] = None
    """Fee already paid"""

    prevented_locked: Optional[str] = None
    """Amount (buy) or quantity (sell) cancelled by self-match prevention"""

    prevented_volume: Optional[str] = None
    """Order quantity cancelled by self-match prevention"""

    price: Optional[str] = None
    """Order price. When state=trade, this is the execution price."""

    remaining_fee: Optional[str] = None
    """Remaining fee"""

    remaining_volume: Optional[str] = None
    """Remaining order quantity after execution"""

    reserved_fee: Optional[str] = None
    """Fee reserved for this order"""

    smp_type: Optional[Literal["reduce", "cancel_maker", "cancel_taker"]] = None
    """Self-match prevention type"""

    state: Optional[Literal["wait", "watch", "trade", "done", "cancel", "prevented"]] = None
    """Order status"""

    stream_type: Optional[Literal["SNAPSHOT", "REALTIME"]] = None
    """Stream type (snapshot or realtime)"""

    time_in_force: Optional[Literal["ioc", "fok", "post_only"]] = None
    """IOC/FOK/POST ONLY order condition"""

    timestamp: Optional[int] = None
    """Timestamp (ms)"""

    trade_fee: Optional[str] = None
    """Fee incurred on execution. Null when state is not trade."""

    trade_timestamp: Optional[int] = None
    """Trade timestamp (ms)"""

    trade_uuid: Optional[str] = None
    """Trade unique ID"""

    trades_count: Optional[int] = None
    """Number of executions for this order"""

    uuid: Optional[str] = None
    """Order unique ID"""

    volume: Optional[str] = None
    """Order quantity. When state=trade, this is the executed quantity."""


class MyAssetAsset(BaseModel):
    """Asset entry"""

    balance: Optional[str] = None
    """Available balance"""

    currency: Optional[str] = None
    """Currency code (uppercase)"""

    locked: Optional[str] = None
    """Balance locked in open orders"""


class MyAsset(BaseModel):
    """My asset (MyAsset) stream message payload"""

    type: Literal["myAsset"]
    """Data type"""

    asset_timestamp: Optional[int] = None
    """Asset timestamp (ms)"""

    asset_uuid: Optional[str] = None
    """Asset unique ID"""

    assets: Optional[List[MyAssetAsset]] = None
    """List of asset entries"""

    stream_type: Optional[Literal["SNAPSHOT", "REALTIME"]] = None
    """Stream type (snapshot or realtime)"""

    timestamp: Optional[int] = None
    """Timestamp (ms)"""


ConnectPrivateServerEvent: TypeAlias = Annotated[Union[MyOrder, MyAsset], PropertyInfo(discriminator="type")]
