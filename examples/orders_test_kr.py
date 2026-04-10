"""주문 생성 테스트 시나리오.

주문 생성 테스트 API를 사용하여 실제 주문 없이 다양한 주문 유형을 검증하는 예제입니다.
  - 주문 가능 정보 확인
  - 지정가 매수/매도 테스트
  - 시장가 매수/매도 테스트
  - 최유리 매수/매도 테스트 (IOC)
  - 잘못된 주문 요청 검증

주문 생성 테스트 API는 실제 주문과 동일한 검증 과정을 거치지만,
주문이 실제로 생성되지 않으므로 수수료 없이 안전하게 테스트할 수 있습니다.
응답으로 반환된 UUID는 주문 조회나 취소에 사용할 수 없습니다.

실행:
    UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/orders_test_kr.py
"""

from __future__ import annotations

from decimal import ROUND_DOWN, Decimal, getcontext

from upbit import Upbit

getcontext().prec = 16

# ---------------------------------------------------------------------------
# 설정값
# ---------------------------------------------------------------------------

MARKET = "KRW-BTC"
TEST_VOLUME = "0.0001"


def _divider(title: str) -> None:
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}")


# ---------------------------------------------------------------------------
# 호가 단위 헬퍼
# ---------------------------------------------------------------------------


def _round_price(price: Decimal, tick_size: Decimal) -> str:
    """호가 단위(tick_size)에 맞게 내림 처리한 가격 문자열을 반환."""
    rounded = (price // tick_size) * tick_size
    if tick_size >= 1:
        return f"{rounded:.0f}"
    return str(rounded.quantize(tick_size, rounding=ROUND_DOWN))


# ---------------------------------------------------------------------------
# 1. 주문 가능 정보 확인
# ---------------------------------------------------------------------------


def check_order_chance(client: Upbit) -> None:
    _divider("1. 주문 가능 정보 확인")

    chance = client.orders.retrieve_chance(market=MARKET)

    print(f"  마켓:          {MARKET}")
    print(f"  매수 수수료:   {chance.bid_fee}")
    print(f"  매도 수수료:   {chance.ask_fee}")
    print(f"  매수 주문유형: {chance.market.bid_types}")
    print(f"  매도 주문유형: {chance.market.ask_types}")
    print(f"  최소 매수금액: {chance.market.bid.min_total}")
    print(f"  최소 매도금액: {chance.market.ask.min_total}")


# ---------------------------------------------------------------------------
# 2. 지정가 매수/매도 테스트
# ---------------------------------------------------------------------------


def test_limit_orders(client: Upbit) -> None:
    _divider("2. 지정가 매수/매도 테스트")

    # 호가 단위(tick_size) 조회
    # WARNING: 이 예제는 주문 시마다 호가 단위를 API로 조회합니다.
    # 실 서비스에서는 매 주문마다 호가 단위를 조회하는 것은 권장하지 않습니다.
    # 정확한 호가 단위 정책은 업비트 공식 문서를 참고하세요.
    instruments = client.orderbooks.list_instruments(markets=MARKET)
    tick_size = Decimal(instruments[0].tick_size)
    print(f"  호가 단위:     {tick_size}")

    # 최고 매수호가 조회
    orderbooks = client.orderbooks.list(markets=MARKET)
    best_bid = Decimal(orderbooks[0].orderbook_units[0].bid_price)
    print(f"  최고 매수호가: {best_bid:,.0f} KRW")

    # --- 지정가 매수 (3% 할인) ---
    bid_price = _round_price(best_bid * Decimal("0.97"), tick_size)
    print(f"\n  [지정가 매수]")
    print(f"  주문 가격:     {int(bid_price):,} KRW (3% 할인)")
    print(f"  주문 수량:     {TEST_VOLUME}")

    bid_order = client.orders.test_create(
        market=MARKET,
        side="bid",
        ord_type="limit",
        price=bid_price,
        volume=TEST_VOLUME,
    )
    print(f"  → UUID:  {bid_order.uuid}")
    print(f"  → 상태:  {bid_order.state}")
    print(f"  → 유형:  {bid_order.ord_type}")

    # --- 지정가 매도 (3% 할증) ---
    ask_price = _round_price(best_bid * Decimal("1.03"), tick_size)
    print(f"\n  [지정가 매도]")
    print(f"  주문 가격:     {int(ask_price):,} KRW (3% 할증)")
    print(f"  주문 수량:     {TEST_VOLUME}")

    ask_order = client.orders.test_create(
        market=MARKET,
        side="ask",
        ord_type="limit",
        price=ask_price,
        volume=TEST_VOLUME,
    )
    print(f"  → UUID:  {ask_order.uuid}")
    print(f"  → 상태:  {ask_order.state}")
    print(f"  → 유형:  {ask_order.ord_type}")


# ---------------------------------------------------------------------------
# 3. 시장가 매수/매도 테스트
# ---------------------------------------------------------------------------


def test_market_orders(client: Upbit) -> None:
    _divider("3. 시장가 매수/매도 테스트")

    # 최소 주문금액 조회
    chance = client.orders.retrieve_chance(market=MARKET)
    min_total = Decimal(chance.market.bid.min_total)

    # --- 시장가 매수 (총액 지정) ---
    print(f"  [시장가 매수]")
    print(f"  주문 금액:     {min_total:,.0f} KRW (최소 주문금액)")

    buy_order = client.orders.test_create(
        market=MARKET,
        side="bid",
        ord_type="price",
        price=str(min_total),
    )
    print(f"  → UUID:  {buy_order.uuid}")
    print(f"  → 상태:  {buy_order.state}")
    print(f"  → 유형:  {buy_order.ord_type}")

    # --- 시장가 매도 (수량 지정) ---
    print(f"\n  [시장가 매도]")
    print(f"  주문 수량:     {TEST_VOLUME}")

    sell_order = client.orders.test_create(
        market=MARKET,
        side="ask",
        ord_type="market",
        volume=TEST_VOLUME,
    )
    print(f"  → UUID:  {sell_order.uuid}")
    print(f"  → 상태:  {sell_order.state}")
    print(f"  → 유형:  {sell_order.ord_type}")


# ---------------------------------------------------------------------------
# 4. 최유리 매수/매도 테스트 (IOC)
# ---------------------------------------------------------------------------


def test_best_orders(client: Upbit) -> None:
    _divider("4. 최유리 매수/매도 테스트 (IOC)")

    # 최소 주문금액 조회
    chance = client.orders.retrieve_chance(market=MARKET)
    min_total = Decimal(chance.market.bid.min_total)

    # --- 최유리 매수 (총액 지정, IOC) ---
    print(f"  [최유리 매수 — IOC]")
    print(f"  주문 금액:     {min_total:,.0f} KRW (최소 주문금액)")

    bid_order = client.orders.test_create(
        market=MARKET,
        side="bid",
        ord_type="best",
        price=str(min_total),
        time_in_force="ioc",
    )
    print(f"  → UUID:  {bid_order.uuid}")
    print(f"  → 상태:  {bid_order.state}")
    print(f"  → 유형:  {bid_order.ord_type}")

    # --- 최유리 매도 (수량 지정, IOC) ---
    print(f"\n  [최유리 매도 — IOC]")
    print(f"  주문 수량:     {TEST_VOLUME}")

    ask_order = client.orders.test_create(
        market=MARKET,
        side="ask",
        ord_type="best",
        volume=TEST_VOLUME,
        time_in_force="ioc",
    )
    print(f"  → UUID:  {ask_order.uuid}")
    print(f"  → 상태:  {ask_order.state}")
    print(f"  → 유형:  {ask_order.ord_type}")


# ---------------------------------------------------------------------------
# 5. 잘못된 주문 요청 검증
# ---------------------------------------------------------------------------


def test_validation(client: Upbit) -> None:
    _divider("5. 잘못된 주문 요청 검증")

    # --- 존재하지 않는 마켓 ---
    print(f"  [검증] 존재하지 않는 마켓 (KRW-INVALID)")
    try:
        client.orders.test_create(
            market="KRW-INVALID",
            side="bid",
            ord_type="limit",
            price="10000",
            volume="1",
        )
        print("  → 예상과 다르게 성공했습니다.")
    except Exception as e:
        print(f"  → 에러 발생 (정상): {e}")

    # --- 지정가 주문에 가격 누락 ---
    print(f"\n  [검증] 지정가 주문 가격 누락")
    try:
        client.orders.test_create(
            market=MARKET,
            side="bid",
            ord_type="limit",
            volume=TEST_VOLUME,
        )
        print("  → 예상과 다르게 성공했습니다.")
    except Exception as e:
        print(f"  → 에러 발생 (정상): {e}")


# ---------------------------------------------------------------------------
# 실행
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    client = Upbit()

    check_order_chance(client)
    test_limit_orders(client)
    test_market_orders(client)
    test_best_orders(client)
    test_validation(client)

    print(f"\n{'=' * 60}")
    print("  주문 테스트 시나리오 완료")
    print(f"{'=' * 60}")
    print("\n  ※ 주문 생성 테스트 API는 실제 주문을 생성하지 않습니다.")
    print("    반환된 UUID는 주문 조회/취소에 사용할 수 없습니다.")