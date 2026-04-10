
from typing import List, Optional
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "TradingPairListResponse",
    "TradingPairListResponseItem",
    "TradingPairListResponseItemMarketEvent",
    "TradingPairListResponseItemMarketEventCaution",
]


class TradingPairListResponseItemMarketEventCaution(BaseModel):
    """Caution item status.

    If flagged, one or more of the following alert types may apply.
    """

    concentration_of_small_accounts: Optional[bool] = FieldInfo(alias="CONCENTRATION_OF_SMALL_ACCOUNTS", default=None)
    """Concentration of small accounts alert."""

    deposit_amount_soaring: Optional[bool] = FieldInfo(alias="DEPOSIT_AMOUNT_SOARING", default=None)
    """Deposit amount surge alert."""

    global_price_differences: Optional[bool] = FieldInfo(alias="GLOBAL_PRICE_DIFFERENCES", default=None)
    """Global price difference alert."""

    price_fluctuations: Optional[bool] = FieldInfo(alias="PRICE_FLUCTUATIONS", default=None)
    """Price fluctuation alert."""

    trading_volume_soaring: Optional[bool] = FieldInfo(alias="TRADING_VOLUME_SOARING", default=None)
    """Trading volume surge alert."""


class TradingPairListResponseItemMarketEvent(BaseModel):
    """Market alert information."""

    caution: Optional[TradingPairListResponseItemMarketEventCaution] = None
    """Caution item status.

    If flagged, one or more of the following alert types may apply.
    """

    warning: Optional[bool] = None
    """Whether the trading pair is flagged as a warning item."""


class TradingPairListResponseItem(BaseModel):
    english_name: str
    """English name of the digital asset."""

    korean_name: str
    """Korean name of the digital asset."""

    market: str
    """Trading pair code representing the market.

    [Example]: "SGD-BTC"
    """

    market_event: Optional[TradingPairListResponseItemMarketEvent] = None
    """Market alert information."""

    market_warning: Optional[Literal["NONE", "CAUTION"]] = None
    """Trading pair warning status."""


TradingPairListResponse: TypeAlias = List[TradingPairListResponseItem]
