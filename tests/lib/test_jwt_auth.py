from __future__ import annotations

from typing import TYPE_CHECKING, Any
from urllib.parse import unquote

if TYPE_CHECKING:

    def _jwt_decode(token: str | bytes, key: str | bytes = "", algorithms: list[str] | None = None, **kwargs: Any) -> dict[str, Any]: ...

    def _jwt_get_unverified_header(token: str | bytes) -> dict[str, Any]: ...

else:
    from jwt import decode as _jwt_decode, get_unverified_header as _jwt_get_unverified_header

from upbit.lib.jwt_auth import create_jwt_token

ACCESS_KEY = "test-access-key-0123456789abcdef"
SECRET_KEY = "test-secret-key-0123456789abcdef"


class TestCreateJwtToken:
    def test_basic_token_structure(self) -> None:
        token = create_jwt_token(ACCESS_KEY, SECRET_KEY)
        decoded = _jwt_decode(token, SECRET_KEY, algorithms=["HS256"])

        assert decoded["access_key"] == ACCESS_KEY
        assert "nonce" in decoded
        assert "query_hash" not in decoded
        assert "query_hash_alg" not in decoded

    def test_token_with_query_params(self) -> None:
        params = {"market": "KRW-BTC", "side": "bid"}
        token = create_jwt_token(ACCESS_KEY, SECRET_KEY, query_params=params)
        decoded = _jwt_decode(token, SECRET_KEY, algorithms=["HS256"])

        assert decoded["access_key"] == ACCESS_KEY
        assert "nonce" in decoded
        assert "query_hash" in decoded
        assert decoded["query_hash_alg"] == "SHA512"

    def test_query_hash_is_sha512(self) -> None:
        import hashlib
        from urllib.parse import urlencode

        params = {"market": "KRW-BTC"}
        token = create_jwt_token(ACCESS_KEY, SECRET_KEY, query_params=params)
        decoded = _jwt_decode(token, SECRET_KEY, algorithms=["HS256"])

        expected_hash = hashlib.sha512(urlencode(params).encode()).hexdigest()
        assert decoded["query_hash"] == expected_hash

    def test_nonce_uniqueness(self) -> None:
        token1 = create_jwt_token(ACCESS_KEY, SECRET_KEY)
        token2 = create_jwt_token(ACCESS_KEY, SECRET_KEY)

        decoded1 = _jwt_decode(token1, SECRET_KEY, algorithms=["HS256"])
        decoded2 = _jwt_decode(token2, SECRET_KEY, algorithms=["HS256"])

        assert decoded1["nonce"] != decoded2["nonce"]

    def test_empty_params_no_query_hash(self) -> None:
        token = create_jwt_token(ACCESS_KEY, SECRET_KEY, query_params={})
        decoded = _jwt_decode(token, SECRET_KEY, algorithms=["HS256"])

        assert "query_hash" not in decoded

    def test_none_params_no_query_hash(self) -> None:
        token = create_jwt_token(ACCESS_KEY, SECRET_KEY, query_params=None)
        decoded = _jwt_decode(token, SECRET_KEY, algorithms=["HS256"])

        assert "query_hash" not in decoded

    def test_algorithm_is_hs256(self) -> None:
        token = create_jwt_token(ACCESS_KEY, SECRET_KEY)
        header = _jwt_get_unverified_header(token)
        assert header["alg"] == "HS256"

    def test_query_hash_uses_provided_qs_configuration(self) -> None:
        import hashlib

        from upbit._qs import Querystring

        params = {"uuids": ["uuid-1", "uuid-2", "uuid-3"]}

        for array_format in ("brackets", "repeat"):
            qs = Querystring(array_format=array_format)  # type: ignore[arg-type]
            token = create_jwt_token(ACCESS_KEY, SECRET_KEY, query_params=params, qs=qs)
            decoded = _jwt_decode(token, SECRET_KEY, algorithms=["HS256"])

            expected_query_string = unquote(qs.stringify(params))
            expected_hash = hashlib.sha512(expected_query_string.encode()).hexdigest()

            assert decoded["query_hash"] == expected_hash, f"Failed for array_format={array_format!r}"
