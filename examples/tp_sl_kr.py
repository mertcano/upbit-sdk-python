"""TP/SL (익절/손절) 자동 매도 시나리오.

업비트 Exchange API를 사용하여 현재가를 폴링하고,
목표가(익절) 또는 손절가에 도달하면 시장가 매도를 실행하는 예제입니다.
  - 현재가 조회 및 TP/SL 가격 계산
  - 가격 모니터링 (REST 폴링)
  - 시장가 매도 실행

업비트 API는 예약주문(스톱/리밋)을 지원하지 않으므로,
클라이언트 사이드에서 폴링 방식으로 구현합니다.

Dry run (기본):
    현재가 기준, 주문 실행 안 함. 동작 확인용으로 바로 실행할 수 있습니다.

실제 실행 (DRY_RUN=false):
    평균 매수가 기준, 실제 매도 주문 실행. 반드시 보유 자산이 있어야 합니다.

실행:
    # Dry run (기본) — 모니터링만, 주문 없음
    UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/tp_sl_kr.py

    # 실제 실행 — 평균 매수가 기준, 실제 매도
    DRY_RUN=false UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/tp_sl_kr.py
"""

from __future__ import annotations

import os
import time
from decimal import Decimal, getcontext

from upbit import Upbit

getcontext().prec = 16

# ---------------------------------------------------------------------------
# 설정값
# ---------------------------------------------------------------------------

MARKET = "KRW-BTC"
SELL_VOLUME = "0.0001"
TP_PERCENT = Decimal("3")  # 익절 기준: +3%
SL_PERCENT = Decimal("2")  # 손절 기준: -2%
POLL_INTERVAL = 1  # 폴링 간격 (초)
MAX_POLLS = 10  # 최대 폴링 횟수 (10초)

# DRY_RUN=false 로 설정하면 실제 주문 실행
DRY_RUN = os.environ.get("DRY_RUN", "true").lower() != "false"


def _divider(title: str) -> None:
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}")


def _current_price(client: Upbit) -> Decimal:
    """현재가를 조회한다."""
    tickers = client.tickers.list_by_trading_pairs(markets=MARKET)
    return Decimal(tickers[0].trade_price)


# ---------------------------------------------------------------------------
# 1. 사전 점검 + TP/SL 설정
# ---------------------------------------------------------------------------


def setup(client: Upbit) -> tuple[Decimal, Decimal]:
    """기준가를 결정하고 TP/SL 가격을 계산한다.

    Dry run: 현재가 기준.
    실제 실행: 잔고 확인 → 평균 매수가 기준.
    """
    mode_label = "DRY RUN" if DRY_RUN else "실제 실행"
    _divider(f"1. TP/SL 설정 [{mode_label}]")

    current = _current_price(client)

    if DRY_RUN:
        base_price = current
        print(f"  기준가:     {base_price:>14,.0f} KRW (현재가)")
    else:
        coin = MARKET.split("-")[1]
        try:
            accounts = client.accounts.list()
        except Exception as e:
            raise SystemExit(f"  [오류] 계좌 조회 실패 (API 키를 확인하세요): {e}") from None

        target = next((a for a in accounts if a.currency == coin), None)
        if target is None or Decimal(target.balance) == 0:
            raise SystemExit(f"  [오류] {coin} 보유량이 없습니다.")

        balance = Decimal(target.balance)
        if balance < Decimal(SELL_VOLUME):
            raise SystemExit(
                f"  [오류] {coin} 보유량({balance:.8f})이 매도 수량({SELL_VOLUME})보다 적습니다."
            )

        base_price = Decimal(target.avg_buy_price)
        print(f"  잔고:       {coin} {balance:.8f}")
        print(f"  기준가:     {base_price:>14,.0f} KRW (평균 매수가)")
        print(f"  현재가:     {current:>14,.0f} KRW")

    tp_price = base_price * (1 + TP_PERCENT / 100)
    sl_price = base_price * (1 - SL_PERCENT / 100)

    print(f"  마켓:       {MARKET}")
    print(f"  매도 수량:  {SELL_VOLUME}")
    print(f"  익절 가격:  {tp_price:>14,.0f} KRW (+{TP_PERCENT}%)")
    print(f"  손절 가격:  {sl_price:>14,.0f} KRW (-{SL_PERCENT}%)")
    print(f"  폴링 간격:  {POLL_INTERVAL}초 × 최대 {MAX_POLLS}회")
    if DRY_RUN:
        print(f"\n  ※ Dry run 모드: 주문이 실행되지 않습니다.")

    return tp_price, sl_price


# ---------------------------------------------------------------------------
# 2. 가격 모니터링
# ---------------------------------------------------------------------------


def monitor_price(client: Upbit, tp_price: Decimal, sl_price: Decimal) -> str:
    """현재가를 폴링하여 TP/SL 도달 여부를 판정한다.

    Returns:
        "tp" — 익절 가격 도달
        "sl" — 손절 가격 도달
        "timeout" — 최대 폴링 횟수 초과
    """
    _divider("2. 가격 모니터링 시작")

    for poll in range(1, MAX_POLLS + 1):
        current = _current_price(client)

        print(f"  [{poll:>3}/{MAX_POLLS}] 현재가: {current:>14,.0f} KRW", end="")

        if current >= tp_price:
            print("  → 익절 도달!")
            return "tp"
        if current <= sl_price:
            print("  → 손절 도달!")
            return "sl"

        print()

        if poll < MAX_POLLS:
            time.sleep(POLL_INTERVAL)

    print(f"\n  최대 폴링 횟수({MAX_POLLS}회)에 도달했습니다.")
    return "timeout"


# ---------------------------------------------------------------------------
# 3. 시장가 매도 실행
# ---------------------------------------------------------------------------


def execute_sell(client: Upbit, trigger: str) -> None:
    """트리거 결과에 따라 시장가 매도를 실행한다."""
    _divider(f"3. 매도 실행 (트리거: {'익절' if trigger == 'tp' else '손절'})")

    if DRY_RUN:
        print("  [건너뜀] Dry run 모드이므로 실제 주문을 생략합니다.")
        return

    order = client.orders.create(
        market=MARKET,
        side="ask",
        ord_type="market",
        volume=SELL_VOLUME,
    )
    print(f"  주문 생성 완료")
    print(f"  UUID:   {order.uuid}")
    print(f"  상태:   {order.state}")

    # 체결 대기
    info = order  # 폴링 전 초기값
    for _ in range(20):
        info = client.orders.retrieve(uuid=order.uuid)
        if info.state in ("done", "cancel"):
            break
        time.sleep(0.5)

    print(f"  체결 상태: {info.state}")
    print(f"  체결 수량: {info.executed_volume}")
    if info.trades:
        total = sum(Decimal(t.funds) for t in info.trades if t.funds)
        print(f"  체결 금액: {total:>14,.0f} KRW")


# ---------------------------------------------------------------------------
# 실행
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    client = Upbit()

    tp_price, sl_price = setup(client)

    trigger = monitor_price(client, tp_price, sl_price)

    if trigger == "timeout":
        print("\n  시간 초과로 매도를 실행하지 않습니다.")
    else:
        execute_sell(client, trigger)

    print(f"\n{'=' * 60}")
    print("  TP/SL 시나리오 완료")
    print(f"{'=' * 60}")
    print("\n  ※ 이 예제는 교육 목적으로 작성되었습니다.")
    print("    실제 투자에 사용할 경우 발생하는 손실에 대해 책임지지 않습니다.")
