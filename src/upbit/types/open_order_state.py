
from typing_extensions import Literal, TypeAlias

__all__ = ["OpenOrderState"]

OpenOrderState: TypeAlias = Literal["wait", "watch"]
