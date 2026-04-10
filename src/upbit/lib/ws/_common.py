from __future__ import annotations

import json
import uuid
from typing import Any, Dict, List, Union, Optional

__all__ = [
    "_build_subscription",
    "_build_list_subscriptions_request",
    "_build_public_types",
    "_build_private_types",
]


def _build_subscription(types: Dict[str, Union[List[str], bool]]) -> list[Any]:
    msgs: list[Any] = [{"ticket": str(uuid.uuid4())}]
    for type_name, value in types.items():
        entry: Dict[str, Any] = {"type": type_name}
        if isinstance(value, list):
            entry["codes"] = value
        msgs.append(entry)
    return msgs


def _build_list_subscriptions_request() -> str:
    return json.dumps([{"ticket": str(uuid.uuid4())}, {"method": "LIST_SUBSCRIPTIONS"}])


def _build_public_types(
    ticker: Optional[List[str]] = None,
    trade: Optional[List[str]] = None,
    orderbook: Optional[List[str]] = None,
    candle: Optional[Dict[str, List[str]]] = None,
) -> Dict[str, Union[List[str], bool]]:
    types: Dict[str, Union[List[str], bool]] = {}
    if ticker is not None:
        types["ticker"] = ticker
    if trade is not None:
        types["trade"] = trade
    if orderbook is not None:
        types["orderbook"] = orderbook
    if candle is not None:
        for interval, codes in candle.items():
            types[f"candle.{interval}"] = codes
    return types


def _build_private_types(
    my_order: Optional[List[str]] = None,
    my_asset: Optional[bool] = None,
) -> Dict[str, Union[List[str], bool]]:
    types: Dict[str, Union[List[str], bool]] = {}
    if my_order is not None:
        types["myOrder"] = my_order
    if my_asset:
        types["myAsset"] = True
    return types
