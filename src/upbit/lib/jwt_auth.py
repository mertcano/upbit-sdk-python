from __future__ import annotations

import uuid
import hashlib
from typing import TYPE_CHECKING, Any, Mapping, Optional
from urllib.parse import unquote

if TYPE_CHECKING:

    def _jwt_encode(payload: dict[str, Any], key: str, algorithm: str = "HS256") -> str: ...

else:
    from jwt import encode as _jwt_encode

from upbit._qs import Querystring


def create_jwt_token(
    access_key: str,
    secret_key: str,
    query_params: Optional[Mapping[str, Any]] = None,
    qs: Optional[Querystring] = None,
) -> str:
    """Create a JWT token for Upbit API authentication.

    Args:
        access_key: Upbit API access key.
        secret_key: Upbit API secret key.
        query_params: Optional query parameters to include in the query hash.
        qs: Optional Querystring instance for stringify query parameters. If not provided, a default instance will be used.

    Returns:
        Encoded JWT token string.
    """
    payload: dict[str, str] = {
        "access_key": access_key,
        "nonce": str(uuid.uuid4()),
    }

    if query_params:
        _qs = qs if qs is not None else Querystring()
        query_string = unquote(_qs.stringify(query_params))
        query_hash = hashlib.sha512(query_string.encode()).hexdigest()
        payload["query_hash"] = query_hash
        payload["query_hash_alg"] = "SHA512"

    return _jwt_encode(payload, secret_key, algorithm="HS256")
