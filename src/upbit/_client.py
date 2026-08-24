
from __future__ import annotations

import os
from typing import TYPE_CHECKING, Any, Dict, Mapping, Optional, cast
from typing_extensions import Self, Literal, override

import httpx

from . import _exceptions
from ._qs import Querystring
from ._types import (
    Omit,
    Timeout,
    NotGiven,
    Transport,
    ProxiesTypes,
    RequestOptions,
    not_given,
)
from ._utils import is_given
from ._compat import cached_property
from ._models import SecurityOptions, FinalRequestOptions
from ._version import __version__
from ._streaming import Stream as Stream, AsyncStream as AsyncStream
from ._exceptions import APIStatusError
from ._base_client import (
    DEFAULT_MAX_RETRIES,
    SyncAPIClient,
    AsyncAPIClient,
    get_python_runtime,
    get_python_version,
)

if TYPE_CHECKING:
    from .lib.ws import WsStream, AsyncWsStream
    from .resources import (
        orders,
        trades,
        candles,
        tickers,
        accounts,
        api_keys,
        deposits,
        withdraws,
        orderbooks,
        travel_rule,
        trading_pairs,
        wallet_status,
    )
    from .resources.orders import OrdersResource, AsyncOrdersResource
    from .resources.trades import TradesResource, AsyncTradesResource
    from .resources.candles import CandlesResource, AsyncCandlesResource
    from .resources.tickers import TickersResource, AsyncTickersResource
    from .resources.accounts import AccountsResource, AsyncAccountsResource
    from .resources.api_keys import APIKeysResource, AsyncAPIKeysResource
    from .resources.deposits import DepositsResource, AsyncDepositsResource
    from .resources.withdraws import WithdrawsResource, AsyncWithdrawsResource
    from .resources.ws_public import WsPublicResource, AsyncWsPublicResource
    from .resources.orderbooks import OrderbooksResource, AsyncOrderbooksResource
    from .resources.ws_private import WsPrivateResource, AsyncWsPrivateResource
    from .resources.travel_rule import TravelRuleResource, AsyncTravelRuleResource
    from .resources.trading_pairs import TradingPairsResource, AsyncTradingPairsResource
    from .resources.wallet_status import WalletStatusResource, AsyncWalletStatusResource

__all__ = [
    "ENVIRONMENTS",
    "Timeout",
    "Transport",
    "ProxiesTypes",
    "RequestOptions",
    "Upbit",
    "AsyncUpbit",
    "Client",
    "AsyncClient",
]

ENVIRONMENTS: Dict[str, str] = {
    "kr": "https://api.upbit.com",
    "sg": "https://sg-api.upbit.com",
    "id": "https://id-api.upbit.com",
    "th": "https://th-api.upbit.com",
}


class Upbit(SyncAPIClient):
    # client options
    access_key: str | None
    secret_key: str | None

    websocket_base_url: str | httpx.URL | None
    """Base URL for WebSocket connections.

    If not specified, the default base URL will be used, with 'wss://' replacing the
    'http://' or 'https://' scheme. For example: 'http://example.com' becomes
    'wss://example.com'
    """

    _environment: Literal["kr", "sg", "id", "th"] | NotGiven

    def __init__(
        self,
        *,
        access_key: str | None = None,
        secret_key: str | None = None,
        environment: Literal["kr", "sg", "id", "th"] | NotGiven = not_given,
        base_url: str | httpx.URL | None | NotGiven = not_given,
        websocket_base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        # Configure a custom httpx client.
        # We provide a `DefaultHttpxClient` class that you can pass to retain the default values we use for `limits`, `timeout` & `follow_redirects`.
        # See the [httpx documentation](https://www.python-httpx.org/api/#client) for more details.
        http_client: httpx.Client | None = None,
        # Enable or disable schema validation for data returned by the API.
        # When enabled an error APIResponseValidationError is raised
        # if the API responds with invalid data for the expected schema.
        #
        # This parameter may be removed or changed in the future.
        # If you rely on this feature, please open a GitHub issue
        # outlining your use-case to help us decide if it should be
        # part of our public interface in the future.
        _strict_response_validation: bool = False,
    ) -> None:
        """Construct a new synchronous Upbit client instance.

        This automatically infers the following arguments from their corresponding environment variables if they are not provided:
        - `access_key` from `UPBIT_ACCESS_KEY`
        - `secret_key` from `UPBIT_SECRET_KEY`
        """
        if access_key is None:
            access_key = os.environ.get("UPBIT_ACCESS_KEY")
        self.access_key = access_key

        if secret_key is None:
            secret_key = os.environ.get("UPBIT_SECRET_KEY")
        self.secret_key = secret_key

        self.websocket_base_url = websocket_base_url

        self._environment = environment

        base_url_env = os.environ.get("UPBIT_BASE_URL")
        if is_given(base_url) and base_url is not None:
            # cast required because mypy doesn't understand the type narrowing
            base_url = cast("str | httpx.URL", base_url)  # pyright: ignore[reportUnnecessaryCast]
        elif is_given(environment):
            if base_url_env and base_url is not None:
                raise ValueError(
                    "Ambiguous URL; The `UPBIT_BASE_URL` env var and the `environment` argument are given. If you want to use the environment, you must pass base_url=None",
                )

            try:
                base_url = ENVIRONMENTS[environment]
            except KeyError as exc:
                raise ValueError(f"Unknown environment: {environment}") from exc
        elif base_url_env is not None:
            base_url = base_url_env
        else:
            self._environment = environment = "kr"

            try:
                base_url = ENVIRONMENTS[environment]
            except KeyError as exc:
                raise ValueError(f"Unknown environment: {environment}") from exc

        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )

    @cached_property
    def accounts(self) -> AccountsResource:
        from .resources.accounts import AccountsResource

        return AccountsResource(self)

    @cached_property
    def travel_rule(self) -> TravelRuleResource:
        from .resources.travel_rule import TravelRuleResource

        return TravelRuleResource(self)

    @cached_property
    def wallet_status(self) -> WalletStatusResource:
        from .resources.wallet_status import WalletStatusResource

        return WalletStatusResource(self)

    @cached_property
    def api_keys(self) -> APIKeysResource:
        from .resources.api_keys import APIKeysResource

        return APIKeysResource(self)

    @cached_property
    def orders(self) -> OrdersResource:
        from .resources.orders import OrdersResource

        return OrdersResource(self)

    @cached_property
    def withdraws(self) -> WithdrawsResource:
        from .resources.withdraws import WithdrawsResource

        return WithdrawsResource(self)

    @cached_property
    def deposits(self) -> DepositsResource:
        from .resources.deposits import DepositsResource

        return DepositsResource(self)

    @cached_property
    def trading_pairs(self) -> TradingPairsResource:
        from .resources.trading_pairs import TradingPairsResource

        return TradingPairsResource(self)

    @cached_property
    def tickers(self) -> TickersResource:
        from .resources.tickers import TickersResource

        return TickersResource(self)

    @cached_property
    def orderbooks(self) -> OrderbooksResource:
        from .resources.orderbooks import OrderbooksResource

        return OrderbooksResource(self)

    @cached_property
    def trades(self) -> TradesResource:
        from .resources.trades import TradesResource

        return TradesResource(self)

    @cached_property
    def candles(self) -> CandlesResource:
        from .resources.candles import CandlesResource

        return CandlesResource(self)

    @cached_property
    def ws_public(self) -> WsPublicResource:
        from .resources.ws_public import WsPublicResource

        return WsPublicResource(self)

    @cached_property
    def ws_private(self) -> WsPrivateResource:
        from .resources.ws_private import WsPrivateResource

        return WsPrivateResource(self)

    @cached_property
    def ws_stream(self) -> WsStream:
        from .lib.ws import WsStream

        return WsStream(self)

    @cached_property
    def with_raw_response(self) -> UpbitWithRawResponse:
        return UpbitWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> UpbitWithStreamedResponse:
        return UpbitWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="brackets")

    @override
    def _auth_headers(self, security: SecurityOptions) -> dict[str, str]:
        return {}

    @override
    def _build_headers(
        self,
        options: FinalRequestOptions,
        *,
        retries_taken: int = 0,
        query_params: Mapping[str, Any] | None = None,
    ) -> httpx.Headers:
        headers = super()._build_headers(options, query_params=query_params)
        if options.security.get("bearer_auth", False):
            access_key = self.access_key
            secret_key = self.secret_key
            if access_key is not None and secret_key is not None:
                from .lib.jwt_auth import create_jwt_token

                _json_data: Any = options.json_data
                signed_query_params: Optional[Mapping[str, Any]] = cast(
                    Optional[Mapping[str, Any]],
                    query_params
                    if query_params is not None
                    else (options.params or (_json_data if isinstance(_json_data, dict) else None)),
                )
                token = create_jwt_token(access_key, secret_key, signed_query_params, qs=self.qs)
                headers["authorization"] = f"Bearer {token}"
        return headers

    @property
    @override
    def auth_headers(self) -> dict[str, str]:
        access_key = self.access_key
        secret_key = self.secret_key
        if access_key is not None and secret_key is not None:
            from .lib.jwt_auth import create_jwt_token

            token = create_jwt_token(access_key, secret_key, qs=self.qs)
            return {"Authorization": f"Bearer {token}"}
        return {}

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            "X-Upbit-SDK-Lang": "python",
            "X-Upbit-SDK-Version": self._version,
            "X-Upbit-Runtime": get_python_runtime(),
            "X-Upbit-Runtime-Version": get_python_version(),
            **self._custom_headers,
        }

    def copy(
        self,
        *,
        access_key: str | None = None,
        secret_key: str | None = None,
        websocket_base_url: str | httpx.URL | None = None,
        environment: Literal["kr", "sg", "id", "th"] | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        http_client: httpx.Client | None = None,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str] | None = None,
        set_default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        """
        Create a new client instance re-using the same options given to the current client with optional overriding.
        """
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")

        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")

        headers = self._custom_headers
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        http_client = http_client or self._client
        return self.__class__(
            access_key=access_key or self.access_key,
            secret_key=secret_key or self.secret_key,
            websocket_base_url=websocket_base_url or self.websocket_base_url,
            base_url=base_url or self.base_url,
            environment=environment or self._environment,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries if is_given(max_retries) else self.max_retries,
            default_headers=headers,
            default_query=params,
            **_extra_kwargs,
        )

    # Alias for `copy` for nicer inline usage, e.g.
    # client.with_options(timeout=10).foo.create(...)
    with_options = copy

    @override
    def _make_status_error(
        self,
        err_msg: str,
        *,
        body: object,
        response: httpx.Response,
        name: str | None = None,
    ) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body, name=name)

        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body, name=name)

        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body, name=name)

        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body, name=name)

        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body, name=name)

        if response.status_code == 418:
            return _exceptions.RateLimitPenaltyError(err_msg, response=response, body=body, name=name)

        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body, name=name)

        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body, name=name)

        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body, name=name, status_code=response.status_code)
        return APIStatusError(err_msg, response=response, body=body, name=name)


class AsyncUpbit(AsyncAPIClient):
    # client options
    access_key: str | None
    secret_key: str | None

    websocket_base_url: str | httpx.URL | None
    """Base URL for WebSocket connections.

    If not specified, the default base URL will be used, with 'wss://' replacing the
    'http://' or 'https://' scheme. For example: 'http://example.com' becomes
    'wss://example.com'
    """

    _environment: Literal["kr", "sg", "id", "th"] | NotGiven

    def __init__(
        self,
        *,
        access_key: str | None = None,
        secret_key: str | None = None,
        environment: Literal["kr", "sg", "id", "th"] | NotGiven = not_given,
        base_url: str | httpx.URL | None | NotGiven = not_given,
        websocket_base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        # Configure a custom httpx client.
        # We provide a `DefaultAsyncHttpxClient` class that you can pass to retain the default values we use for `limits`, `timeout` & `follow_redirects`.
        # See the [httpx documentation](https://www.python-httpx.org/api/#asyncclient) for more details.
        http_client: httpx.AsyncClient | None = None,
        # Enable or disable schema validation for data returned by the API.
        # When enabled an error APIResponseValidationError is raised
        # if the API responds with invalid data for the expected schema.
        #
        # This parameter may be removed or changed in the future.
        # If you rely on this feature, please open a GitHub issue
        # outlining your use-case to help us decide if it should be
        # part of our public interface in the future.
        _strict_response_validation: bool = False,
    ) -> None:
        """Construct a new async AsyncUpbit client instance.

        This automatically infers the following arguments from their corresponding environment variables if they are not provided:
        - `access_key` from `UPBIT_ACCESS_KEY`
        - `secret_key` from `UPBIT_SECRET_KEY`
        """
        if access_key is None:
            access_key = os.environ.get("UPBIT_ACCESS_KEY")
        self.access_key = access_key

        if secret_key is None:
            secret_key = os.environ.get("UPBIT_SECRET_KEY")
        self.secret_key = secret_key

        self.websocket_base_url = websocket_base_url

        self._environment = environment

        base_url_env = os.environ.get("UPBIT_BASE_URL")
        if is_given(base_url) and base_url is not None:
            # cast required because mypy doesn't understand the type narrowing
            base_url = cast("str | httpx.URL", base_url)  # pyright: ignore[reportUnnecessaryCast]
        elif is_given(environment):
            if base_url_env and base_url is not None:
                raise ValueError(
                    "Ambiguous URL; The `UPBIT_BASE_URL` env var and the `environment` argument are given. If you want to use the environment, you must pass base_url=None",
                )

            try:
                base_url = ENVIRONMENTS[environment]
            except KeyError as exc:
                raise ValueError(f"Unknown environment: {environment}") from exc
        elif base_url_env is not None:
            base_url = base_url_env
        else:
            self._environment = environment = "kr"

            try:
                base_url = ENVIRONMENTS[environment]
            except KeyError as exc:
                raise ValueError(f"Unknown environment: {environment}") from exc

        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )

    @cached_property
    def accounts(self) -> AsyncAccountsResource:
        from .resources.accounts import AsyncAccountsResource

        return AsyncAccountsResource(self)

    @cached_property
    def travel_rule(self) -> AsyncTravelRuleResource:
        from .resources.travel_rule import AsyncTravelRuleResource

        return AsyncTravelRuleResource(self)

    @cached_property
    def wallet_status(self) -> AsyncWalletStatusResource:
        from .resources.wallet_status import AsyncWalletStatusResource

        return AsyncWalletStatusResource(self)

    @cached_property
    def api_keys(self) -> AsyncAPIKeysResource:
        from .resources.api_keys import AsyncAPIKeysResource

        return AsyncAPIKeysResource(self)

    @cached_property
    def orders(self) -> AsyncOrdersResource:
        from .resources.orders import AsyncOrdersResource

        return AsyncOrdersResource(self)

    @cached_property
    def withdraws(self) -> AsyncWithdrawsResource:
        from .resources.withdraws import AsyncWithdrawsResource

        return AsyncWithdrawsResource(self)

    @cached_property
    def deposits(self) -> AsyncDepositsResource:
        from .resources.deposits import AsyncDepositsResource

        return AsyncDepositsResource(self)

    @cached_property
    def trading_pairs(self) -> AsyncTradingPairsResource:
        from .resources.trading_pairs import AsyncTradingPairsResource

        return AsyncTradingPairsResource(self)

    @cached_property
    def tickers(self) -> AsyncTickersResource:
        from .resources.tickers import AsyncTickersResource

        return AsyncTickersResource(self)

    @cached_property
    def orderbooks(self) -> AsyncOrderbooksResource:
        from .resources.orderbooks import AsyncOrderbooksResource

        return AsyncOrderbooksResource(self)

    @cached_property
    def trades(self) -> AsyncTradesResource:
        from .resources.trades import AsyncTradesResource

        return AsyncTradesResource(self)

    @cached_property
    def candles(self) -> AsyncCandlesResource:
        from .resources.candles import AsyncCandlesResource

        return AsyncCandlesResource(self)

    @cached_property
    def ws_public(self) -> AsyncWsPublicResource:
        from .resources.ws_public import AsyncWsPublicResource

        return AsyncWsPublicResource(self)

    @cached_property
    def ws_private(self) -> AsyncWsPrivateResource:
        from .resources.ws_private import AsyncWsPrivateResource

        return AsyncWsPrivateResource(self)

    @cached_property
    def ws_stream(self) -> AsyncWsStream:
        from .lib.ws import AsyncWsStream

        return AsyncWsStream(self)

    @cached_property
    def with_raw_response(self) -> AsyncUpbitWithRawResponse:
        return AsyncUpbitWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncUpbitWithStreamedResponse:
        return AsyncUpbitWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="brackets")

    @override
    def _auth_headers(self, security: SecurityOptions) -> dict[str, str]:
        return {}

    @override
    def _build_headers(
        self,
        options: FinalRequestOptions,
        *,
        retries_taken: int = 0,
        query_params: Mapping[str, Any] | None = None,
    ) -> httpx.Headers:
        headers = super()._build_headers(options, query_params=query_params)
        if options.security.get("bearer_auth", False):
            access_key = self.access_key
            secret_key = self.secret_key
            if access_key is not None and secret_key is not None:
                from .lib.jwt_auth import create_jwt_token

                _json_data: Any = options.json_data
                signed_query_params: Optional[Mapping[str, Any]] = cast(
                    Optional[Mapping[str, Any]],
                    query_params
                    if query_params is not None
                    else (options.params or (_json_data if isinstance(_json_data, dict) else None)),
                )
                token = create_jwt_token(access_key, secret_key, signed_query_params, qs=self.qs)
                headers["authorization"] = f"Bearer {token}"
        return headers

    @property
    @override
    def auth_headers(self) -> dict[str, str]:
        access_key = self.access_key
        secret_key = self.secret_key
        if access_key is not None and secret_key is not None:
            from .lib.jwt_auth import create_jwt_token

            token = create_jwt_token(access_key, secret_key, qs=self.qs)
            return {"Authorization": f"Bearer {token}"}
        return {}

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            "X-Upbit-SDK-Lang": "python",
            "X-Upbit-SDK-Version": self._version,
            "X-Upbit-Runtime": get_python_runtime(),
            "X-Upbit-Runtime-Version": get_python_version(),
            **self._custom_headers,
        }

    def copy(
        self,
        *,
        access_key: str | None = None,
        secret_key: str | None = None,
        websocket_base_url: str | httpx.URL | None = None,
        environment: Literal["kr", "sg", "id", "th"] | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        http_client: httpx.AsyncClient | None = None,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str] | None = None,
        set_default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        """
        Create a new client instance re-using the same options given to the current client with optional overriding.
        """
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")

        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")

        headers = self._custom_headers
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        http_client = http_client or self._client
        return self.__class__(
            access_key=access_key or self.access_key,
            secret_key=secret_key or self.secret_key,
            websocket_base_url=websocket_base_url or self.websocket_base_url,
            base_url=base_url or self.base_url,
            environment=environment or self._environment,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries if is_given(max_retries) else self.max_retries,
            default_headers=headers,
            default_query=params,
            **_extra_kwargs,
        )

    # Alias for `copy` for nicer inline usage, e.g.
    # client.with_options(timeout=10).foo.create(...)
    with_options = copy

    @override
    def _make_status_error(
        self,
        err_msg: str,
        *,
        body: object,
        response: httpx.Response,
        name: str | None = None,
    ) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body, name=name)

        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body, name=name)

        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body, name=name)

        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body, name=name)

        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body, name=name)

        if response.status_code == 418:
            return _exceptions.RateLimitPenaltyError(err_msg, response=response, body=body, name=name)

        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body, name=name)

        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body, name=name)

        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body, name=name, status_code=response.status_code)
        return APIStatusError(err_msg, response=response, body=body, name=name)


class UpbitWithRawResponse:
    _client: Upbit

    def __init__(self, client: Upbit) -> None:
        self._client = client

    @cached_property
    def accounts(self) -> accounts.AccountsResourceWithRawResponse:
        from .resources.accounts import AccountsResourceWithRawResponse

        return AccountsResourceWithRawResponse(self._client.accounts)

    @cached_property
    def travel_rule(self) -> travel_rule.TravelRuleResourceWithRawResponse:
        from .resources.travel_rule import TravelRuleResourceWithRawResponse

        return TravelRuleResourceWithRawResponse(self._client.travel_rule)

    @cached_property
    def wallet_status(self) -> wallet_status.WalletStatusResourceWithRawResponse:
        from .resources.wallet_status import WalletStatusResourceWithRawResponse

        return WalletStatusResourceWithRawResponse(self._client.wallet_status)

    @cached_property
    def api_keys(self) -> api_keys.APIKeysResourceWithRawResponse:
        from .resources.api_keys import APIKeysResourceWithRawResponse

        return APIKeysResourceWithRawResponse(self._client.api_keys)

    @cached_property
    def orders(self) -> orders.OrdersResourceWithRawResponse:
        from .resources.orders import OrdersResourceWithRawResponse

        return OrdersResourceWithRawResponse(self._client.orders)

    @cached_property
    def withdraws(self) -> withdraws.WithdrawsResourceWithRawResponse:
        from .resources.withdraws import WithdrawsResourceWithRawResponse

        return WithdrawsResourceWithRawResponse(self._client.withdraws)

    @cached_property
    def deposits(self) -> deposits.DepositsResourceWithRawResponse:
        from .resources.deposits import DepositsResourceWithRawResponse

        return DepositsResourceWithRawResponse(self._client.deposits)

    @cached_property
    def trading_pairs(self) -> trading_pairs.TradingPairsResourceWithRawResponse:
        from .resources.trading_pairs import TradingPairsResourceWithRawResponse

        return TradingPairsResourceWithRawResponse(self._client.trading_pairs)

    @cached_property
    def tickers(self) -> tickers.TickersResourceWithRawResponse:
        from .resources.tickers import TickersResourceWithRawResponse

        return TickersResourceWithRawResponse(self._client.tickers)

    @cached_property
    def orderbooks(self) -> orderbooks.OrderbooksResourceWithRawResponse:
        from .resources.orderbooks import OrderbooksResourceWithRawResponse

        return OrderbooksResourceWithRawResponse(self._client.orderbooks)

    @cached_property
    def trades(self) -> trades.TradesResourceWithRawResponse:
        from .resources.trades import TradesResourceWithRawResponse

        return TradesResourceWithRawResponse(self._client.trades)

    @cached_property
    def candles(self) -> candles.CandlesResourceWithRawResponse:
        from .resources.candles import CandlesResourceWithRawResponse

        return CandlesResourceWithRawResponse(self._client.candles)


class AsyncUpbitWithRawResponse:
    _client: AsyncUpbit

    def __init__(self, client: AsyncUpbit) -> None:
        self._client = client

    @cached_property
    def accounts(self) -> accounts.AsyncAccountsResourceWithRawResponse:
        from .resources.accounts import AsyncAccountsResourceWithRawResponse

        return AsyncAccountsResourceWithRawResponse(self._client.accounts)

    @cached_property
    def travel_rule(self) -> travel_rule.AsyncTravelRuleResourceWithRawResponse:
        from .resources.travel_rule import AsyncTravelRuleResourceWithRawResponse

        return AsyncTravelRuleResourceWithRawResponse(self._client.travel_rule)

    @cached_property
    def wallet_status(self) -> wallet_status.AsyncWalletStatusResourceWithRawResponse:
        from .resources.wallet_status import AsyncWalletStatusResourceWithRawResponse

        return AsyncWalletStatusResourceWithRawResponse(self._client.wallet_status)

    @cached_property
    def api_keys(self) -> api_keys.AsyncAPIKeysResourceWithRawResponse:
        from .resources.api_keys import AsyncAPIKeysResourceWithRawResponse

        return AsyncAPIKeysResourceWithRawResponse(self._client.api_keys)

    @cached_property
    def orders(self) -> orders.AsyncOrdersResourceWithRawResponse:
        from .resources.orders import AsyncOrdersResourceWithRawResponse

        return AsyncOrdersResourceWithRawResponse(self._client.orders)

    @cached_property
    def withdraws(self) -> withdraws.AsyncWithdrawsResourceWithRawResponse:
        from .resources.withdraws import AsyncWithdrawsResourceWithRawResponse

        return AsyncWithdrawsResourceWithRawResponse(self._client.withdraws)

    @cached_property
    def deposits(self) -> deposits.AsyncDepositsResourceWithRawResponse:
        from .resources.deposits import AsyncDepositsResourceWithRawResponse

        return AsyncDepositsResourceWithRawResponse(self._client.deposits)

    @cached_property
    def trading_pairs(self) -> trading_pairs.AsyncTradingPairsResourceWithRawResponse:
        from .resources.trading_pairs import AsyncTradingPairsResourceWithRawResponse

        return AsyncTradingPairsResourceWithRawResponse(self._client.trading_pairs)

    @cached_property
    def tickers(self) -> tickers.AsyncTickersResourceWithRawResponse:
        from .resources.tickers import AsyncTickersResourceWithRawResponse

        return AsyncTickersResourceWithRawResponse(self._client.tickers)

    @cached_property
    def orderbooks(self) -> orderbooks.AsyncOrderbooksResourceWithRawResponse:
        from .resources.orderbooks import AsyncOrderbooksResourceWithRawResponse

        return AsyncOrderbooksResourceWithRawResponse(self._client.orderbooks)

    @cached_property
    def trades(self) -> trades.AsyncTradesResourceWithRawResponse:
        from .resources.trades import AsyncTradesResourceWithRawResponse

        return AsyncTradesResourceWithRawResponse(self._client.trades)

    @cached_property
    def candles(self) -> candles.AsyncCandlesResourceWithRawResponse:
        from .resources.candles import AsyncCandlesResourceWithRawResponse

        return AsyncCandlesResourceWithRawResponse(self._client.candles)


class UpbitWithStreamedResponse:
    _client: Upbit

    def __init__(self, client: Upbit) -> None:
        self._client = client

    @cached_property
    def accounts(self) -> accounts.AccountsResourceWithStreamingResponse:
        from .resources.accounts import AccountsResourceWithStreamingResponse

        return AccountsResourceWithStreamingResponse(self._client.accounts)

    @cached_property
    def travel_rule(self) -> travel_rule.TravelRuleResourceWithStreamingResponse:
        from .resources.travel_rule import TravelRuleResourceWithStreamingResponse

        return TravelRuleResourceWithStreamingResponse(self._client.travel_rule)

    @cached_property
    def wallet_status(self) -> wallet_status.WalletStatusResourceWithStreamingResponse:
        from .resources.wallet_status import WalletStatusResourceWithStreamingResponse

        return WalletStatusResourceWithStreamingResponse(self._client.wallet_status)

    @cached_property
    def api_keys(self) -> api_keys.APIKeysResourceWithStreamingResponse:
        from .resources.api_keys import APIKeysResourceWithStreamingResponse

        return APIKeysResourceWithStreamingResponse(self._client.api_keys)

    @cached_property
    def orders(self) -> orders.OrdersResourceWithStreamingResponse:
        from .resources.orders import OrdersResourceWithStreamingResponse

        return OrdersResourceWithStreamingResponse(self._client.orders)

    @cached_property
    def withdraws(self) -> withdraws.WithdrawsResourceWithStreamingResponse:
        from .resources.withdraws import WithdrawsResourceWithStreamingResponse

        return WithdrawsResourceWithStreamingResponse(self._client.withdraws)

    @cached_property
    def deposits(self) -> deposits.DepositsResourceWithStreamingResponse:
        from .resources.deposits import DepositsResourceWithStreamingResponse

        return DepositsResourceWithStreamingResponse(self._client.deposits)

    @cached_property
    def trading_pairs(self) -> trading_pairs.TradingPairsResourceWithStreamingResponse:
        from .resources.trading_pairs import TradingPairsResourceWithStreamingResponse

        return TradingPairsResourceWithStreamingResponse(self._client.trading_pairs)

    @cached_property
    def tickers(self) -> tickers.TickersResourceWithStreamingResponse:
        from .resources.tickers import TickersResourceWithStreamingResponse

        return TickersResourceWithStreamingResponse(self._client.tickers)

    @cached_property
    def orderbooks(self) -> orderbooks.OrderbooksResourceWithStreamingResponse:
        from .resources.orderbooks import OrderbooksResourceWithStreamingResponse

        return OrderbooksResourceWithStreamingResponse(self._client.orderbooks)

    @cached_property
    def trades(self) -> trades.TradesResourceWithStreamingResponse:
        from .resources.trades import TradesResourceWithStreamingResponse

        return TradesResourceWithStreamingResponse(self._client.trades)

    @cached_property
    def candles(self) -> candles.CandlesResourceWithStreamingResponse:
        from .resources.candles import CandlesResourceWithStreamingResponse

        return CandlesResourceWithStreamingResponse(self._client.candles)


class AsyncUpbitWithStreamedResponse:
    _client: AsyncUpbit

    def __init__(self, client: AsyncUpbit) -> None:
        self._client = client

    @cached_property
    def accounts(self) -> accounts.AsyncAccountsResourceWithStreamingResponse:
        from .resources.accounts import AsyncAccountsResourceWithStreamingResponse

        return AsyncAccountsResourceWithStreamingResponse(self._client.accounts)

    @cached_property
    def travel_rule(self) -> travel_rule.AsyncTravelRuleResourceWithStreamingResponse:
        from .resources.travel_rule import AsyncTravelRuleResourceWithStreamingResponse

        return AsyncTravelRuleResourceWithStreamingResponse(self._client.travel_rule)

    @cached_property
    def wallet_status(self) -> wallet_status.AsyncWalletStatusResourceWithStreamingResponse:
        from .resources.wallet_status import AsyncWalletStatusResourceWithStreamingResponse

        return AsyncWalletStatusResourceWithStreamingResponse(self._client.wallet_status)

    @cached_property
    def api_keys(self) -> api_keys.AsyncAPIKeysResourceWithStreamingResponse:
        from .resources.api_keys import AsyncAPIKeysResourceWithStreamingResponse

        return AsyncAPIKeysResourceWithStreamingResponse(self._client.api_keys)

    @cached_property
    def orders(self) -> orders.AsyncOrdersResourceWithStreamingResponse:
        from .resources.orders import AsyncOrdersResourceWithStreamingResponse

        return AsyncOrdersResourceWithStreamingResponse(self._client.orders)

    @cached_property
    def withdraws(self) -> withdraws.AsyncWithdrawsResourceWithStreamingResponse:
        from .resources.withdraws import AsyncWithdrawsResourceWithStreamingResponse

        return AsyncWithdrawsResourceWithStreamingResponse(self._client.withdraws)

    @cached_property
    def deposits(self) -> deposits.AsyncDepositsResourceWithStreamingResponse:
        from .resources.deposits import AsyncDepositsResourceWithStreamingResponse

        return AsyncDepositsResourceWithStreamingResponse(self._client.deposits)

    @cached_property
    def trading_pairs(self) -> trading_pairs.AsyncTradingPairsResourceWithStreamingResponse:
        from .resources.trading_pairs import AsyncTradingPairsResourceWithStreamingResponse

        return AsyncTradingPairsResourceWithStreamingResponse(self._client.trading_pairs)

    @cached_property
    def tickers(self) -> tickers.AsyncTickersResourceWithStreamingResponse:
        from .resources.tickers import AsyncTickersResourceWithStreamingResponse

        return AsyncTickersResourceWithStreamingResponse(self._client.tickers)

    @cached_property
    def orderbooks(self) -> orderbooks.AsyncOrderbooksResourceWithStreamingResponse:
        from .resources.orderbooks import AsyncOrderbooksResourceWithStreamingResponse

        return AsyncOrderbooksResourceWithStreamingResponse(self._client.orderbooks)

    @cached_property
    def trades(self) -> trades.AsyncTradesResourceWithStreamingResponse:
        from .resources.trades import AsyncTradesResourceWithStreamingResponse

        return AsyncTradesResourceWithStreamingResponse(self._client.trades)

    @cached_property
    def candles(self) -> candles.AsyncCandlesResourceWithStreamingResponse:
        from .resources.candles import AsyncCandlesResourceWithStreamingResponse

        return AsyncCandlesResourceWithStreamingResponse(self._client.candles)


Client = Upbit

AsyncClient = AsyncUpbit
