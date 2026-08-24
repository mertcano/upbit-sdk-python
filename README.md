English | [한국어](./README_KR.md)

# Upbit Python API library

<!-- prettier-ignore -->
[![PyPI version](https://img.shields.io/pypi/v/upbit-sdk.svg?label=pypi)](https://pypi.org/project/upbit-sdk/)

The Upbit Python library provides convenient access to the Upbit REST API from any Python 3.9+
application. The library includes type definitions for all request params and response fields,
and offers both synchronous and asynchronous clients powered by [httpx](https://github.com/encode/httpx).

## Documentation

The REST API documentation can be found on [docs.upbit.com](https://docs.upbit.com). The full API of this library can be found in [api.md](api.md).

## Installation

```sh
pip install upbit-sdk
```

## Usage

The full API of this library can be found in [api.md](api.md).

```python
import os
from upbit import Upbit

client = Upbit(
    access_key=os.environ.get("UPBIT_ACCESS_KEY"),
    secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    # or 'kr' | 'id' | 'th'; defaults to "kr".
    # environment="sg",
)

accounts = client.accounts.list()
```

For more runnable examples, see the scripts in [`examples/`](examples/).

While you can provide a `access_key` keyword argument,
we recommend using [python-dotenv](https://pypi.org/project/python-dotenv/)
to add `UPBIT_ACCESS_KEY="My Access Key"` and `UPBIT_SECRET_KEY="My Secret Key"`
to your `.env` file
so that your Access Key is not stored in source control.

## Async usage

Simply import `AsyncUpbit` instead of `Upbit` and use `await` with each API call:

```python
import os
import asyncio
from upbit import AsyncUpbit

client = AsyncUpbit(
    access_key=os.environ.get("UPBIT_ACCESS_KEY"),
    secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    # or 'kr' | 'id' | 'th'; defaults to "kr".
    # environment="sg",
)


async def main() -> None:
    accounts = await client.accounts.list()


asyncio.run(main())
```

Functionality between the synchronous and asynchronous clients is otherwise identical.

### With aiohttp

By default, the async client uses `httpx` for HTTP requests. However, for improved concurrency performance you may also use `aiohttp` as the HTTP backend.

You can enable it by instantiating the client with `http_client=DefaultAioHttpClient()`:

```python
import os
import asyncio
from upbit import DefaultAioHttpClient
from upbit import AsyncUpbit


async def main() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
        http_client=DefaultAioHttpClient(),
    ) as client:
        accounts = await client.accounts.list()


asyncio.run(main())
```

## Using types

Nested request parameters are [TypedDicts](https://docs.python.org/3/library/typing.html#typing.TypedDict). Responses are [Pydantic models](https://docs.pydantic.dev) which also provide helper methods for things like:

- Serializing back into JSON, `model.to_json()`
- Converting to a dictionary, `model.to_dict()`

Typed requests and responses provide autocomplete and documentation within your editor. If you would like to see type errors in VS Code to help catch bugs earlier, set `python.analysis.typeCheckingMode` to `basic`.

## Pagination

List methods in the Upbit API are paginated.

This library provides auto-paginating iterators with each list response, so you do not have to request successive pages manually:

```python
from upbit import Upbit

client = Upbit()

all_orders = []
# Automatically fetches more pages as needed.
for order in client.orders.list_open():
    # Do something with order here
    all_orders.append(order)
print(all_orders)
```

Or, asynchronously:

```python
import asyncio
from upbit import AsyncUpbit

client = AsyncUpbit()


async def main() -> None:
    all_orders = []
    # Iterate through items across all pages, issuing requests as needed.
    async for order in client.orders.list_open():
        all_orders.append(order)
    print(all_orders)


asyncio.run(main())
```

Alternatively, you can use the `.has_next_page()`, `.next_page_info()`, or `.get_next_page()` methods for more granular control working with pages:

```python
first_page = await client.orders.list_open()
if first_page.has_next_page():
    print(f"will fetch next page using these details: {first_page.next_page_info()}")
    next_page = await first_page.get_next_page()
    print(f"number of items we just fetched: {len(next_page.items)}")

# Remove `await` for non-async usage.
```

Or just work directly with the returned data:

```python
first_page = await client.orders.list_open()
for order in first_page.items:
    print(order.paid_fee)

# Remove `await` for non-async usage.
```

## Handling errors

When the library is unable to connect to the API (for example, due to network connection problems or a timeout), a subclass of `upbit.APIConnectionError` is raised.

When the API returns a non-success status code (that is, 4xx or 5xx
response), a subclass of `upbit.APIStatusError` is raised, containing `status_code` and `response` properties.

All errors inherit from `upbit.APIError`.

```python
import upbit
from upbit import Upbit

client = Upbit()

try:
    client.accounts.list()
except upbit.APIConnectionError as e:
    print("The server could not be reached")
    print(e.__cause__)  # an underlying Exception, likely raised within httpx.
except upbit.RateLimitError as e:
    print("A 429 status code was received; we should back off a bit.")
except upbit.APIStatusError as e:
    print("Another non-200-range status code was received")
    print(e.status_code)
    print(e.response)
```

Error codes are as follows:

| Status Code | Error Type                 |
|-------------|----------------------------|
| 400         | `BadRequestError`          |
| 401         | `AuthenticationError`      |
| 403         | `PermissionDeniedError`    |
| 404         | `NotFoundError`            |
| 418         | `RateLimitPenaltyError`    |
| 422         | `UnprocessableEntityError` |
| 429         | `RateLimitError`           |
| >=500       | `InternalServerError`      |
| N/A         | `APIConnectionError`       |

### Retries

Certain errors are automatically retried 2 times by default, with a short exponential backoff.
For safety, automatic retries are limited to idempotent HTTP methods (`GET`, `HEAD`, `OPTIONS`, `PUT`, and `DELETE`).
Non-idempotent methods such as `POST` and `PATCH` are never replayed automatically, because a response or connection failure can occur after the server has already applied the side effect.
Connection errors (for example, due to a network connectivity problem), 408 Request Timeout, 409 Conflict,
429 Rate Limit, and >=500 Internal errors are retried by default for eligible methods.

You can use the `max_retries` option to configure or disable retry settings:

```python
from upbit import Upbit

# Configure the default for all requests:
client = Upbit(
    # default is 2
    max_retries=0,
)

# Or, configure per-request:
client.with_options(max_retries=5).accounts.list()
```

### Timeouts

By default requests time out after 1 minute. You can configure this with a `timeout` option,
which accepts a float or an [`httpx.Timeout`](https://www.python-httpx.org/advanced/timeouts/#fine-tuning-the-configuration) object:

```python
import httpx
from upbit import Upbit

# Configure the default for all requests:
client = Upbit(
    # 20 seconds (default is 1 minute)
    timeout=20.0,
)

# More granular control:
client = Upbit(
    timeout=httpx.Timeout(60.0, read=5.0, write=10.0, connect=2.0),
)

# Override per-request:
client.with_options(timeout=5.0).accounts.list()
```

On timeout, an `APITimeoutError` is thrown.

Note that eligible idempotent requests that time out are [retried twice by default](#retries).

## Advanced

### Logging

We use the standard library [`logging`](https://docs.python.org/3/library/logging.html) module.

You can enable logging by setting the environment variable `UPBIT_LOG` to `info`.

```shell
$ export UPBIT_LOG=info
```

Or to `debug` for more verbose logging.

### How to tell whether `None` means `null` or missing

In an API response, a field may be explicitly `null`, or missing entirely; in either case, its value is `None` in this library. You can differentiate the two cases with `.model_fields_set`:

```py
if response.my_field is None:
  if 'my_field' not in response.model_fields_set:
    print('Got json like {}, without a "my_field" key present at all.')
  else:
    print('Got json like {"my_field": null}.')
```

### Accessing raw response data (e.g. headers)

The "raw" Response object can be accessed by prefixing `.with_raw_response.` to any HTTP method call, e.g.,

```py
from upbit import Upbit

client = Upbit()
response = client.accounts.with_raw_response.list()
print(response.headers.get('X-My-Header'))

account = response.parse()  # get the object that `accounts.list()` would have returned
print(account)
```

These methods return an [`APIResponse`](https://github.com/upbit-official/upbit-sdk-python/tree/main/src/upbit/_response.py) object.

The async client returns an [`AsyncAPIResponse`](https://github.com/upbit-official/upbit-sdk-python/tree/main/src/upbit/_response.py) with the same structure, the only difference being `await`able methods for reading the response content.

#### `.with_streaming_response`

The above interface eagerly reads the full response body when you make the request, which may not always be what you want.

To stream the response body, use `.with_streaming_response` instead, which requires a context manager and only reads the response body once you call `.read()`, `.text()`, `.json()`, `.iter_bytes()`, `.iter_text()`, `.iter_lines()` or `.parse()`. In the async client, these are async methods.

```python
with client.accounts.with_streaming_response.list() as response:
    print(response.headers.get("X-My-Header"))

    for line in response.iter_lines():
        print(line)
```

The context manager is required so that the response will reliably be closed.

### Making custom/undocumented requests

This library is typed for convenient access to the documented API.

If you need to access undocumented endpoints, params, or response properties, the library can still be used.

#### Undocumented endpoints

To make requests to undocumented endpoints, you can make requests using `client.get`, `client.post`, and other
http verbs. Options on the client will be respected (such as retries) when making this request.

```py
import httpx

response = client.post(
    "/foo",
    cast_to=httpx.Response,
    body={"my_param": True},
)

print(response.headers.get("x-foo"))
```

#### Undocumented request params

If you want to explicitly send an extra param, you can do so with the `extra_query`, `extra_body`, and `extra_headers` request
options.

#### Undocumented response properties

To access undocumented response properties, you can access the extra fields like `response.unknown_prop`. You
can also get all the extra fields on the Pydantic model as a dict with
[`response.model_extra`](https://docs.pydantic.dev/latest/api/base_model/#pydantic.BaseModel.model_extra).

### Configuring the HTTP client

You can directly override the [httpx client](https://www.python-httpx.org/api/#client) to customize it for your use case, including:

- Support for [proxies](https://www.python-httpx.org/advanced/proxies/)
- Custom [transports](https://www.python-httpx.org/advanced/transports/)
- Additional [advanced](https://www.python-httpx.org/advanced/clients/) functionality

```python
import httpx
from upbit import Upbit, DefaultHttpxClient

client = Upbit(
    # Or use the `UPBIT_BASE_URL` env var
    base_url="http://my.test.server.example.com:8083",
    http_client=DefaultHttpxClient(
        proxy="http://my.test.proxy.example.com",
        transport=httpx.HTTPTransport(local_address="0.0.0.0"),
    ),
)
```

You can also customize the client on a per-request basis by using `with_options()`:

```python
client.with_options(http_client=DefaultHttpxClient(...))
```

### Managing HTTP resources

By default the library closes underlying HTTP connections whenever the client is [garbage collected](https://docs.python.org/3/reference/datamodel.html#object.__del__). You can manually close the client using the `.close()` method if desired, or with a context manager that closes when exiting.

```py
from upbit import Upbit

with Upbit() as client:
  # make requests here
  ...

# HTTP client is now closed
```

## Versioning

This package generally follows [SemVer](https://semver.org/spec/v2.0.0.html) conventions, though certain backwards-incompatible changes may be released as minor versions:

1. Changes that only affect static types, without breaking runtime behavior.
2. Changes to library internals which are technically public but not intended or documented for external use.
3. Changes that we do not expect to impact the vast majority of users in practice.

We take backwards-compatibility seriously and work hard to ensure you can rely on a smooth upgrade experience.

We are keen for your feedback; please contact us at open-api@upbit.com with questions, bugs, or suggestions.

### Determining the installed version

If you've upgraded to the latest version but aren't seeing any new features you were expecting then your python environment is likely still using an older version.

You can determine the version that is being used at runtime with:

```py
import upbit
print(upbit.__version__)
```

## Requirements

Python 3.9 or higher.

## Contributing

The Upbit SDK is in its initial release phase, and public contributions (Issues/PRs) are currently closed.
For bug reports and feedback, please email open-api@upbit.com.
We are considering opening external contribution channels in phases as the SDK becomes more stable.

© 2026 Dunamu Inc. All rights reserved.
