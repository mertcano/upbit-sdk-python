[English](./README.md) | 한국어

# Upbit Python API 라이브러리

<!-- prettier-ignore -->
[![PyPI version](https://img.shields.io/pypi/v/upbit-sdk.svg?label=pypi)](https://pypi.org/project/upbit-sdk/)

Upbit Python 라이브러리는 Python 3.9 이상 환경에서 Upbit REST API를 편리하게 사용할 수 있도록 설계되었습니다. 모든 요청 파라미터와 응답 필드에 대한 타입 정의를 포함하며, [httpx](https://github.com/encode/httpx) 기반의 동기 및 비동기 클라이언트를 모두 지원합니다.

## 문서

REST API 문서는 [docs.upbit.com](https://docs.upbit.com)에서 확인할 수 있습니다. 라이브러리의 전체 API 레퍼런스는 [api.md](api.md)에서 확인하세요.

## 설치

```sh
pip install upbit-sdk
```

## 사용법

라이브러리의 전체 API는 [api.md](api.md)에서 확인하세요.

```python
import os
from upbit import Upbit

client = Upbit(
    access_key=os.environ.get("UPBIT_ACCESS_KEY"),
    secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    # 또는 'kr' | 'id' | 'th'; 기본값은 "kr"
    # environment="sg",
)

accounts = client.accounts.list()
```

실행 가능한 예제는 [`examples/`](examples/) 디렉터리에서 확인할 수 있습니다.

`access_key`를 직접 전달할 수도 있지만, [python-dotenv](https://pypi.org/project/python-dotenv/)를 사용해 `.env` 파일에 `UPBIT_ACCESS_KEY="My Access Key"`와 `UPBIT_SECRET_KEY="My Secret Key"`를 추가해 사용하는 것을 권장합니다. 이렇게 하면 액세스 키가 소스 코드에 노출되지 않습니다.

## 비동기 사용법

비동기 환경에서는 `Upbit` 대신 `AsyncUpbit`을 import하고, 각 API 호출 시 `await`를 사용하세요.

```python
import os
import asyncio
from upbit import AsyncUpbit

client = AsyncUpbit(
    access_key=os.environ.get("UPBIT_ACCESS_KEY"),
    secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    # 또는 'kr' | 'id' | 'th'; 기본값은 "kr"
    # environment="sg",
)


async def main() -> None:
    accounts = await client.accounts.list()


asyncio.run(main())
```

동기 클라이언트와 비동기 클라이언트는 동일한 기능을 제공합니다.

### aiohttp 사용

기본적으로 비동기 클라이언트는 HTTP 요청에 `httpx`를 사용합니다. 더 높은 동시성 성능이 필요하다면 `aiohttp`를 HTTP 백엔드로 사용할 수 있습니다.

`http_client=DefaultAioHttpClient()`를 전달해 클라이언트를 초기화하면 됩니다:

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

## 타입 사용

중첩된 요청 파라미터는 [TypedDict](https://docs.python.org/3/library/typing.html#typing.TypedDict)로 정의되어 있습니다. 응답은 다음과 같은 헬퍼 메서드를 제공하는 [Pydantic 모델](https://docs.pydantic.dev)로 반환됩니다.

* JSON으로 직렬화: `model.to_json()`
* 딕셔너리로 변환: `model.to_dict()`

타입이 정의된 요청 및 응답 덕분에 에디터에서 자동완성과 문서 힌트를 활용할 수 있습니다. VS Code에서 타입 오류를 확인하려면 `python.analysis.typeCheckingMode`를 `basic`으로 설정하세요.

## 페이지네이션

Upbit API의 목록 조회 메서드는 페이지네이션을 지원합니다.

이 라이브러리는 각 목록 응답에 자동 페이지네이션 이터레이터를 제공하므로, 다음 페이지를 수동으로 요청할 필요가 없습니다.

```python
from upbit import Upbit

client = Upbit()

all_orders = []
# 필요에 따라 자동으로 다음 페이지를 가져옵니다.
for order in client.orders.list_open():
    # order 처리
    all_orders.append(order)
print(all_orders)
```

비동기 방식:

```python
import asyncio
from upbit import AsyncUpbit

client = AsyncUpbit()


async def main() -> None:
    all_orders = []
    # 필요에 따라 자동으로 다음 페이지를 가져옵니다.
    async for order in client.orders.list_open():
        all_orders.append(order)
    print(all_orders)


asyncio.run(main())
```

더 세밀하게 제어하려면 `.has_next_page()`, `.next_page_info()`, `.get_next_page()` 메서드를 사용하세요.

```python
first_page = await client.orders.list_open()
if first_page.has_next_page():
    print(f"다음 페이지 정보: {first_page.next_page_info()}")
    next_page = await first_page.get_next_page()
    print(f"가져온 항목 수: {len(next_page.items)}")

# 비동기 방식이 아니라면 `await`를 제거하세요.
```

또는 반환된 데이터를 직접 사용할 수도 있습니다.

```python
first_page = await client.orders.list_open()
for order in first_page.items:
    print(order.paid_fee)

# 비동기 방식이 아니라면 `await`를 제거하세요.
```

## 오류 처리

라이브러리가 API에 연결할 수 없는 경우(예: 네트워크 연결 문제 또는 타임아웃)에는 `upbit.APIConnectionError`의 서브클래스가 발생합니다.

API가 성공이 아닌 상태 코드(4xx 또는 5xx)를 반환하면 `upbit.APIStatusError`의 서브클래스가 발생하며, `status_code`와 `response` 속성을 포함합니다.

모든 오류는 `upbit.APIError`를 상속합니다.

```python
import upbit
from upbit import Upbit

client = Upbit()

try:
    client.accounts.list()
except upbit.APIConnectionError as e:
    print("서버에 연결할 수 없습니다")
    print(e.__cause__)  # httpx 내부에서 발생한 예외
except upbit.RateLimitError as e:
    print("429 상태 코드를 받았습니다. 잠시 후 다시 시도하세요.")
except upbit.APIStatusError as e:
    print("2xx 범위를 벗어난 상태 코드를 받았습니다")
    print(e.status_code)
    print(e.response)
```

오류 코드 목록:

| 상태 코드 | 오류 타입                      |
| ----- | -------------------------- |
| 400   | `BadRequestError`          |
| 401   | `AuthenticationError`      |
| 403   | `PermissionDeniedError`    |
| 404   | `NotFoundError`            |
| 418   | `RateLimitPenaltyError`    |
| 422   | `UnprocessableEntityError` |
| 429   | `RateLimitError`           |
| >=500 | `InternalServerError`      |
| N/A   | `APIConnectionError`       |

### 재시도

일부 오류에 대해서는 기본적으로 짧은 지수 백오프와 함께 최대 2회까지 자동으로 재시도합니다. 연결 오류(네트워크 연결 문제 등), 408 Request Timeout, 409 Conflict, 429 Rate Limit, 500 이상 내부 오류는 기본적으로 재시도 대상에 포함됩니다.

`max_retries` 옵션으로 재시도 설정을 변경하거나 비활성화할 수 있습니다.

```python
from upbit import Upbit

# 모든 요청의 기본값 설정:
client = Upbit(
    # 기본값은 2
    max_retries=0,
)

# 또는 요청별 설정:
client.with_options(max_retries=5).accounts.list()
```

### 타임아웃

기본 타임아웃은 1분입니다. `timeout` 옵션으로 설정할 수 있으며, float 또는 [`httpx.Timeout`](https://www.python-httpx.org/advanced/timeouts/#fine-tuning-the-configuration) 객체를 받습니다.

```python
import httpx
from upbit import Upbit

# 모든 요청의 기본값 설정:
client = Upbit(
    # 20초 (기본값은 1분)
    timeout=20.0,
)

# 더 세밀한 제어:
client = Upbit(
    timeout=httpx.Timeout(60.0, read=5.0, write=10.0, connect=2.0),
)

# 요청별 오버라이드:
client.with_options(timeout=5.0).accounts.list()
```

타임아웃이 발생하면 `APITimeoutError`가 발생합니다.

타임아웃된 요청은 [기본적으로 2회 재시도](#재시도)됩니다.

## 고급 기능

### 로깅

표준 라이브러리 [`logging`](https://docs.python.org/3/library/logging.html) 모듈을 사용합니다.

환경 변수 `UPBIT_LOG`를 `info`로 설정하면 로깅이 활성화됩니다.

```shell
$ export UPBIT_LOG=info
```

더 자세한 로그를 보려면 `debug`로 설정하세요.

### `None`이 `null` 값인지 필드 누락인지 구분하는 방법

API 응답에서 필드가 명시적으로 `null`이거나 완전히 누락된 경우, 이 라이브러리에서는 두 경우 모두 `None`으로 표현됩니다. `.model_fields_set`을 사용하면 두 경우를 구분할 수 있습니다.

```py
if response.my_field is None:
  if 'my_field' not in response.model_fields_set:
    print('"my_field" 키 자체가 없는 JSON을 받았습니다.')
  else:
    print('{"my_field": null} 형태의 JSON을 받았습니다.')
```

### 원시 응답 데이터 접근 (예: 헤더)

HTTP 메서드 호출에 `.with_raw_response.`를 붙이면 "원시" Response 객체에 접근할 수 있습니다.

```py
from upbit import Upbit

client = Upbit()
response = client.accounts.with_raw_response.list()
print(response.headers.get('X-My-Header'))

account = response.parse()  # `accounts.list()` 호출 시 반환되는 객체
print(account)
```

이 메서드들은 [`APIResponse`](https://www.github.com/upbit-official/upbit-sdk-python/tree/main/src/upbit/_response.py) 객체를 반환합니다.

#### `.with_streaming_response`

위 인터페이스는 요청 시 응답 본문 전체를 즉시 읽습니다. 스트리밍이 필요한 경우에는 `.with_streaming_response`를 사용하세요. 이때 컨텍스트 매니저를 사용해야 하며, `.read()`, `.text()`, `.json()`, `.iter_bytes()`, `.iter_text()`, `.iter_lines()` 또는 `.parse()`를 호출할 때만 응답 본문을 읽습니다.

```python
with client.accounts.with_streaming_response.list() as response:
    print(response.headers.get("X-My-Header"))

    for line in response.iter_lines():
        print(line)
```

컨텍스트 매니저를 사용해야 응답이 안전하게 닫힙니다.

### 커스텀 요청 / 문서화되지 않은 엔드포인트 사용

이 라이브러리는 문서화된 API를 편리하게 사용할 수 있도록 타입이 정의되어 있습니다.

문서화되지 않은 엔드포인트로 요청을 보내려면 `client.get`, `client.post` 등의 HTTP 메서드를 직접 사용할 수 있습니다.

```py
import httpx

response = client.post(
    "/foo",
    cast_to=httpx.Response,
    body={"my_param": True},
)

print(response.headers.get("x-foo"))
```

추가 파라미터를 직접 전달하려면 `extra_query`, `extra_body`, `extra_headers` 요청 옵션을 사용하세요.

### HTTP 클라이언트 설정

[httpx 클라이언트](https://www.python-httpx.org/api/#client)를 직접 지정해 다음과 같이 커스터마이징할 수 있습니다.

* [프록시](https://www.python-httpx.org/advanced/proxies/) 지원
* 커스텀 [트랜스포트](https://www.python-httpx.org/advanced/transports/)
* 추가 [고급](https://www.python-httpx.org/advanced/clients/) 기능

```python
import httpx
from upbit import Upbit, DefaultHttpxClient

client = Upbit(
    # 또는 `UPBIT_BASE_URL` 환경 변수 사용
    base_url="http://my.test.server.example.com:8083",
    http_client=DefaultHttpxClient(
        proxy="http://my.test.proxy.example.com",
        transport=httpx.HTTPTransport(local_address="0.0.0.0"),
    ),
)
```

`with_options()`를 사용하면 요청별로 클라이언트를 커스터마이징할 수도 있습니다.

```python
client.with_options(http_client=DefaultHttpxClient(...))
```

### HTTP 리소스 관리

기본적으로 클라이언트가 [가비지 컬렉션](https://docs.python.org/3/reference/datamodel.html#object.__del__)될 때 내부 HTTP 연결도 함께 닫힙니다. 필요하다면 `.close()` 메서드로 수동으로 닫거나 컨텍스트 매니저를 사용할 수 있습니다.

```py
from upbit import Upbit

with Upbit() as client:
  # 여기서 요청 수행
  ...

# HTTP 클라이언트가 닫힘
```

## 버전 관리

이 패키지는 일반적으로 [SemVer](https://semver.org/spec/v2.0.0.html) 규약을 따르지만, 일부 하위 호환성에 영향을 주는 변경이 마이너 버전에 포함될 수 있습니다.

1. 런타임 동작에는 영향을 주지 않고 정적 타입만 변경하는 경우
2. 기술적으로는 공개되어 있지만 외부 사용을 의도하지 않았거나 문서화되지 않은 라이브러리 내부 변경.
3. 대부분의 사용자에게 실질적인 영향이 없을 것으로 판단되는 변경

하위 호환성을 중요하게 생각하며, 원활한 업그레이드 경험을 제공하기 위해 노력하고 있습니다.

피드백을 환영합니다. 질문, 버그 제보, 개선 제안이 있다면 open-api@upbit.com 으로 연락해 주세요.

### 설치된 버전 확인

최신 버전으로 업그레이드했는데도 새로운 기능이 보이지 않는다면, 현재 Python 환경에서 이전 버전을 사용하고 있을 수 있습니다.

런타임에서 사용 중인 버전을 확인하려면 다음 코드를 실행하세요.

```py
import upbit
print(upbit.__version__)
```

## 요구사항

Python 3.9 이상이 필요합니다.

## 기여

현재 업비트 SDK는 초기 출시 단계로, 외부 Issue 등록 및 PR 기여는 아직 운영하고 있지 않습니다.
버그 제보나 개선 의견은 개발자 지원 채널(open-api@upbit.com)을 통해 전달해 주시기 바랍니다.
외부 기여 채널은 향후 운영 안정화 상황에 맞춰 순차적으로 오픈하는 방안을 검토하고 있습니다.

© 2026 Dunamu Inc. All rights reserved.
