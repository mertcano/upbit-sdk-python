
from typing_extensions import Literal, TypeAlias

__all__ = ["ClosedOrderState"]

ClosedOrderState: TypeAlias = Literal["done", "cancel"]
