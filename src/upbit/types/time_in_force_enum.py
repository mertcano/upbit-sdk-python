
from typing_extensions import Literal, TypeAlias

__all__ = ["TimeInForceEnum"]

TimeInForceEnum: TypeAlias = Literal["fok", "ioc", "post_only"]
