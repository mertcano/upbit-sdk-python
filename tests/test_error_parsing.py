from __future__ import annotations

import httpx
import pytest
from respx import MockRouter

from upbit import Upbit, AsyncUpbit
from upbit._exceptions import APIStatusError
from upbit._base_client import _parse_error_body

base_url = "http://127.0.0.1:4010"
access_key = "test-access-key"


class TestParseErrorBody:
    def test_shape_b_with_error_wrapper(self) -> None:
        body = {"error": {"name": "not_found", "message": "no Route matched"}}
        message, name = _parse_error_body(body)
        assert message == "no Route matched"
        assert name == "not_found"

    def test_shape_b_rate_limit(self) -> None:
        body = {"error": {"name": "too_many_requests", "message": "Rate limit exceeded"}}
        message, name = _parse_error_body(body)
        assert message == "Rate limit exceeded"
        assert name == "too_many_requests"

    def test_shape_a_flat(self) -> None:
        body = {"name": "some_error", "message": "Something went wrong"}
        message, name = _parse_error_body(body)
        assert message == "Something went wrong"
        assert name == "some_error"

    def test_shape_a_name_only(self) -> None:
        body = {"name": "bare_error"}
        message, name = _parse_error_body(body)
        assert message is None
        assert name == "bare_error"

    def test_int_name_coerced_to_str(self) -> None:
        body = {"error": {"name": 42, "message": "some message"}}
        _, name = _parse_error_body(body)
        assert name == "42"

    def test_missing_name_in_error_dict(self) -> None:
        body = {"error": {"message": "only a message"}}
        message, name = _parse_error_body(body)
        assert message == "only a message"
        assert name is None

    def test_missing_message_in_error_dict(self) -> None:
        body = {"error": {"name": "some_error"}}
        message, name = _parse_error_body(body)
        assert message is None
        assert name == "some_error"

    def test_non_dict_body_string(self) -> None:
        message, name = _parse_error_body("plain error string")
        assert message is None
        assert name is None

    def test_non_dict_body_none(self) -> None:
        message, name = _parse_error_body(None)
        assert message is None
        assert name is None

    def test_empty_dict(self) -> None:
        message, name = _parse_error_body({})
        assert message is None
        assert name is None

    def test_error_value_is_not_dict(self) -> None:
        body = {"error": "string value"}
        message, name = _parse_error_body(body)
        assert message is None
        assert name is None


class TestErrorNameSync:
    def test_name_field_set_on_404(self, respx_mock: MockRouter) -> None:
        respx_mock.get("/v1/accounts").mock(
            return_value=httpx.Response(
                404,
                json={"error": {"name": "not_found", "message": "no Route matched with those values"}},
            )
        )
        client = Upbit(base_url=base_url, access_key=access_key)
        with pytest.raises(APIStatusError) as exc_info:
            client.get("/v1/accounts", cast_to=object)
        exc = exc_info.value
        assert exc.name == "not_found"
        assert exc.status_code == 404
        assert "[not_found]" in str(exc)

    def test_name_field_set_on_429(self, respx_mock: MockRouter) -> None:
        respx_mock.get("/v1/accounts").mock(
            return_value=httpx.Response(
                429,
                json={"error": {"name": "too_many_requests", "message": "Rate limit exceeded"}},
            )
        )
        client = Upbit(base_url=base_url, access_key=access_key)
        with pytest.raises(APIStatusError) as exc_info:
            client.get("/v1/accounts", cast_to=object)
        exc = exc_info.value
        assert exc.name == "too_many_requests"
        assert "[too_many_requests]" in str(exc)

    def test_name_none_when_body_has_no_name(self, respx_mock: MockRouter) -> None:
        respx_mock.get("/v1/accounts").mock(
            return_value=httpx.Response(
                500,
                json={"message": "internal error"},
            )
        )
        client = Upbit(base_url=base_url, access_key=access_key)
        with pytest.raises(APIStatusError) as exc_info:
            client.get("/v1/accounts", cast_to=object)
        assert exc_info.value.name is None

    def test_name_none_on_non_json_body(self, respx_mock: MockRouter) -> None:
        respx_mock.get("/v1/accounts").mock(
            return_value=httpx.Response(503, text="Service Unavailable")
        )
        client = Upbit(base_url=base_url, access_key=access_key)
        with pytest.raises(APIStatusError) as exc_info:
            client.get("/v1/accounts", cast_to=object)
        assert exc_info.value.name is None

    def test_err_msg_format_with_name(self, respx_mock: MockRouter) -> None:
        respx_mock.get("/v1/accounts").mock(
            return_value=httpx.Response(
                418,
                json={"error": {"name": "rate_limit_exceeded_penalty", "message": "You have been temporarily blocked"}},
            )
        )
        client = Upbit(base_url=base_url, access_key=access_key)
        with pytest.raises(APIStatusError) as exc_info:
            client.get("/v1/accounts", cast_to=object)
        exc = exc_info.value
        assert exc.name == "rate_limit_exceeded_penalty"
        assert "418" in str(exc)
        assert "[rate_limit_exceeded_penalty]" in str(exc)
        assert "You have been temporarily blocked" in str(exc)


class TestErrorNameAsync:
    async def test_name_field_set_on_404(self, respx_mock: MockRouter) -> None:
        respx_mock.get("/v1/accounts").mock(
            return_value=httpx.Response(
                404,
                json={"error": {"name": "not_found", "message": "no Route matched with those values"}},
            )
        )
        client = AsyncUpbit(base_url=base_url, access_key=access_key)
        with pytest.raises(APIStatusError) as exc_info:
            await client.get("/v1/accounts", cast_to=object)
        exc = exc_info.value
        assert exc.name == "not_found"
        assert exc.status_code == 404
        assert "[not_found]" in str(exc)

    async def test_name_field_set_on_429(self, respx_mock: MockRouter) -> None:
        respx_mock.get("/v1/accounts").mock(
            return_value=httpx.Response(
                429,
                json={"error": {"name": "too_many_requests", "message": "Rate limit exceeded"}},
            )
        )
        client = AsyncUpbit(base_url=base_url, access_key=access_key)
        with pytest.raises(APIStatusError) as exc_info:
            await client.get("/v1/accounts", cast_to=object)
        exc = exc_info.value
        assert exc.name == "too_many_requests"
        assert "[too_many_requests]" in str(exc)

    async def test_name_none_when_body_has_no_name(self, respx_mock: MockRouter) -> None:
        respx_mock.get("/v1/accounts").mock(
            return_value=httpx.Response(
                500,
                json={"message": "internal error"},
            )
        )
        client = AsyncUpbit(base_url=base_url, access_key=access_key)
        with pytest.raises(APIStatusError) as exc_info:
            await client.get("/v1/accounts", cast_to=object)
        assert exc_info.value.name is None

    async def test_name_none_on_non_json_body(self, respx_mock: MockRouter) -> None:
        respx_mock.get("/v1/accounts").mock(
            return_value=httpx.Response(503, text="Service Unavailable")
        )
        client = AsyncUpbit(base_url=base_url, access_key=access_key)
        with pytest.raises(APIStatusError) as exc_info:
            await client.get("/v1/accounts", cast_to=object)
        assert exc_info.value.name is None
