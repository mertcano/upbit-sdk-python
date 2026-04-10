
from typing_extensions import Literal, TypeAlias

__all__ = ["SmpTypeEnum"]

SmpTypeEnum: TypeAlias = Literal["cancel_maker", "cancel_taker", "reduce"]
