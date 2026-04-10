
from typing_extensions import Literal, TypeAlias

__all__ = ["OrdTypeEnum"]

OrdTypeEnum: TypeAlias = Literal["limit", "price", "market", "best"]
