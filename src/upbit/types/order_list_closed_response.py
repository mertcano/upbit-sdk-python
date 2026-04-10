
from typing import List
from typing_extensions import TypeAlias

from .order import Order

__all__ = ["OrderListClosedResponse"]

OrderListClosedResponse: TypeAlias = List[Order]
