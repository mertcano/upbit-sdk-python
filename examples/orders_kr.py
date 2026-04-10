"""주문 생성 및 관리 시나리오.

업비트 Exchange API를 사용하여 주문을 생성하고 관리하는 예제입니다.
  - 주문 가능 정보 확인
  - 지정가 매수 주문 생성 → 조회 → 취소
  - 시장가 매도 가능 여부 확인
  - 완료 주문 목록 조회

Dry run (기본):
    주문 관련 정보 조회만 수행하며, 실제 주문을 생성하지 않습니다.
    동작 확인용으로 바로 실행할 수 있습니다.

실제 실행 (DRY_RUN=false):
    지정가 매수 주문 생성 → 조회 → 취소를 실행합니다.

실행:
    # Dry run (기본) — 조회만, 주문 없음
    UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/orders_kr.py

    # 실제 실행 — 지정가 매수 → 취소
    DRY_RUN=false UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/orders_kr.py
"""

from __future__ import annotations

import os
import time
from decimal import ROUND_DOWN, Decimal, getcontext

from upbit import Upbit

getcontext().prec = 16

# ---------------------------------------------------------------------------
# 설정값
# ---------------------------------------------------------------------------

MARKET = "KRW-BTC"

# DRY_RUN=false 로 설정하면 실제 주문 실행
DRY_RUN = os.environ.get("DRY_RUN", "true").lower() != "false"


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
# 2. 지정가 매수 주문 → 조회 → 취소
# ---------------------------------------------------------------------------


def limit_bid_and_cancel(client: Upbit) -> None:
    _divider("2. 지정가 매수 → 조회 → 취소")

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

    # 3% 낮은 가격으로 호가 단위 맞춤
    target_price = _round_price(best_bid * Decimal("0.97"), tick_size)
    volume = "0.0001"
    print(f"  주문 가격:     {int(target_price):,} KRW (3% 할인)")
    print(f"  주문 수량:     {volume}")

    if DRY_RUN:
        print("\n  [건너뜀] Dry run 모드이므로 실제 주문을 생략합니다.")
        return

    # 주문 생성
    order = client.orders.create(
        market=MARKET,
        side="bid",
        ord_type="limit",
        price=target_price,
        volume=volume,
    )
    print("\n  주문 생성 완료")
    print(f"  UUID:   {order.uuid}")
    print(f"  상태:   {order.state}")

    # 주문 조회
    info = client.orders.retrieve(uuid=order.uuid)
    print(f"  조회:   상태={info.state}, 체결수량={info.executed_volume}")

    # 주문 취소
    client.orders.cancel(uuid=order.uuid)
    cancelled = order  # 폴링 전 초기값
    for _ in range(10):
        cancelled = client.orders.retrieve(uuid=order.uuid)
        if cancelled.state in ("done", "cancel"):
            break
        time.sleep(0.5)
    print(f"  취소:   상태={cancelled.state}")


# ---------------------------------------------------------------------------
# 3. 보유 자산 확인 + 시장가 매도 가능 여부
# ---------------------------------------------------------------------------


def check_market_sell(client: Upbit) -> None:
    _divider("3. 보유 자산 확인 + 시장가 매도 가능 여부")

    coin = MARKET.split("-")[1]

    accounts = client.accounts.list()
    target = next((a for a in accounts if a.currency == coin), None)

    if target is None or Decimal(target.balance) == 0:
        print(f"  {coin} 보유량이 없습니다.")
    else:
        balance = Decimal(target.balance)
        avg_buy = Decimal(target.avg_buy_price)
        print(f"  보유 자산:   {coin}")
        print(f"  보유 수량:   {balance:.8f}")
        print(f"  평균 매수가: {avg_buy:,.0f} KRW")

    # 시장가 매도 가능 확인
    chance = client.orders.retrieve_chance(market=MARKET)
    if "market" in chance.market.ask_types:
        print("  시장가 매도: 가능")
    else:
        print(f"  시장가 매도: 불가능 (ask_types={chance.market.ask_types})")


# ---------------------------------------------------------------------------
# 4. 완료 주문 목록 조회
# ---------------------------------------------------------------------------


def list_closed_orders(client: Upbit) -> None:
    _divider("4. 완료 주문 목록 조회")

    closed = client.orders.list_closed(market=MARKET, limit=5)
    if not closed:
        print("  완료 주문이 없습니다.")
        return

    print(f"  {'UUID':>10} {'구분':>4} {'유형':>8} {'상태':>6} {'체결수량':>14}")
    print(f"  {'-' * 50}")
    for o in closed:
        side = "매수" if o.side == "bid" else "매도"
        print(
            f"  {o.uuid[:8]}..."
            f" {side:>4}"
            f" {o.ord_type:>8}"
            f" {o.state:>6}"
            f" {o.executed_volume:>14}"
        )


# ---------------------------------------------------------------------------
# 실행
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    client = Upbit()

    check_order_chance(client)
    limit_bid_and_cancel(client)
    check_market_sell(client)
    list_closed_orders(client)

    print(f"\n{'=' * 60}")
    print("  주문 시나리오 완료")
    print(f"{'=' * 60}")
    print("\n  ※ 이 예제는 교육 목적으로 작성되었습니다.")
    print("    실제 투자에 사용할 경우 발생하는 손실에 대해 책임지지 않습니다.")
