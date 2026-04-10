"""DCA (정기 매수) 자동 시장가 매수 시나리오.

업비트 Exchange API를 사용하여 일정 금액을 주기적으로 시장가 매수하는 예제입니다.
  - 현재가 조회 및 매수 설정 확인
  - 지정 횟수만큼 시장가 매수 반복
  - 매수 결과 요약 (총 매수금액, 총 매수수량, 평균 단가)

* 서버 안내: DCA 전략은 봇을 지속적으로 실행해야 하므로
  서버(또는 스케줄러)는 사용자가 직접 구성해야 합니다.
  이 예제는 서버 환경이 갖추어져 있음을 전제로 작성되었습니다.

* 주문 접수 안내: 이 코드의 실행이 주문의 접수를 보장하지 않습니다.
  점검, 네트워크 오류 등으로 주문이 거절될 수 있으며,
  주문 접수 오류에 대한 별도의 처리가 필요합니다.

Dry run (기본):
    현재가 조회만 수행하며, 주문을 실행하지 않습니다.
    동작 확인용으로 바로 실행할 수 있습니다.

실제 실행 (DRY_RUN=false):
    잔고 확인 후 실제 시장가 매수를 실행합니다.
    충분한 KRW 잔고가 있어야 합니다.

실행:
    # Dry run (기본) — 모니터링만, 주문 없음
    UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/dca_kr.py

    # 실제 실행 — 실제 시장가 매수
    DRY_RUN=false UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/dca_kr.py
"""

from __future__ import annotations

import os
import time
from dataclasses import dataclass
from decimal import Decimal, getcontext

from upbit import Upbit

getcontext().prec = 16

# ---------------------------------------------------------------------------
# 설정값
# ---------------------------------------------------------------------------

MARKET = "KRW-BTC"
BUY_AMOUNT = "5000"  # 1회 매수 금액 (KRW)
TOTAL_ROUNDS = 3  # 총 매수 횟수
INTERVAL = 5  # 매수 간격 (초)

# DRY_RUN=false 로 설정하면 실제 주문 실행
DRY_RUN = os.environ.get("DRY_RUN", "true").lower() != "false"

ZERO = Decimal("0")


@dataclass
class BuyResult:
    """단일 매수 라운드 결과."""

    round: int
    spent: Decimal
    volume: Decimal
    success: bool


def _divider(title: str) -> None:
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}")


def _current_price(client: Upbit) -> Decimal:
    """현재가를 조회한다."""
    tickers = client.tickers.list_by_trading_pairs(markets=MARKET)
    return Decimal(tickers[0].trade_price)


# ---------------------------------------------------------------------------
# 1. 사전 점검 + DCA 설정
# ---------------------------------------------------------------------------


def setup(client: Upbit) -> None:
    """매수 설정을 확인하고 잔고를 검증한다.

    Dry run: 현재가만 표시.
    실제 실행: 잔고 확인 → 총 필요 금액 검증.
    """
    mode_label = "DRY RUN" if DRY_RUN else "실제 실행"
    _divider(f"1. DCA 설정 [{mode_label}]")

    current = _current_price(client)
    total_needed = Decimal(BUY_AMOUNT) * TOTAL_ROUNDS

    if DRY_RUN:
        print(f"  현재가:       {current:>14,.0f} KRW")
    else:
        fiat = MARKET.split("-")[0]
        try:
            accounts = client.accounts.list()
        except Exception as e:
            raise SystemExit(f"  [오류] 계좌 조회 실패 (API 키를 확인하세요): {e}") from None

        fiat_account = next((a for a in accounts if a.currency == fiat), None)
        available = Decimal(fiat_account.balance) if fiat_account else ZERO

        if available < total_needed:
            raise SystemExit(
                f"  [오류] {fiat} 잔고({available:,.0f})가 "
                f"총 필요 금액({total_needed:,.0f})보다 적습니다."
            )

        print(f"  현재가:       {current:>14,.0f} KRW")
        print(f"  {fiat} 잔고:  {available:>14,.0f} KRW")

    print(f"  마켓:         {MARKET}")
    print(f"  1회 매수금액: {Decimal(BUY_AMOUNT):>14,.0f} KRW")
    print(f"  매수 횟수:    {TOTAL_ROUNDS}회")
    print(f"  매수 간격:    {INTERVAL}초")
    print(f"  총 필요금액:  {total_needed:>14,.0f} KRW")
    if DRY_RUN:
        print(f"\n  ※ Dry run 모드: 주문이 실행되지 않습니다.")


# ---------------------------------------------------------------------------
# 2. DCA 매수 실행
# ---------------------------------------------------------------------------


def execute_dca(client: Upbit) -> list[BuyResult]:
    """DCA 매수를 실행한다."""
    _divider("2. DCA 매수 실행")

    if DRY_RUN:
        print("  [건너뜀] Dry run 모드이므로 실제 주문을 생략합니다.\n")
        for r in range(1, TOTAL_ROUNDS + 1):
            current = _current_price(client)
            est_volume = Decimal(BUY_AMOUNT) / current
            print(
                f"  [{r}/{TOTAL_ROUNDS}] 현재가: {current:>14,.0f} KRW"
                f"  (예상 수량: {est_volume:.8f})"
            )
            if r < TOTAL_ROUNDS:
                time.sleep(INTERVAL)
        return []

    results: list[BuyResult] = []
    for r in range(1, TOTAL_ROUNDS + 1):
        print(f"\n  [{r}/{TOTAL_ROUNDS}] 시장가 매수 ({BUY_AMOUNT} KRW) ...")

        try:
            result = _execute_single_buy(client, r)
        except Exception as e:
            print(f"  [오류] 주문 처리 중 에러: {e}")
            result = BuyResult(round=r, spent=ZERO, volume=ZERO, success=False)

        results.append(result)

        if r < TOTAL_ROUNDS:
            if result.success:
                print(f"  {INTERVAL}초 후 다음 매수...")
            time.sleep(INTERVAL)

    return results


def _execute_single_buy(client: Upbit, r: int) -> BuyResult:
    """단일 라운드 시장가 매수를 실행한다."""
    order = client.orders.create(
        market=MARKET,
        side="bid",
        ord_type="price",
        price=BUY_AMOUNT,
    )
    print(f"  UUID:   {order.uuid}")
    print(f"  상태:   {order.state}")

    # 체결 대기
    info = order  # 폴링 전 초기값
    for _ in range(20):
        info = client.orders.retrieve(uuid=order.uuid)
        if info.state in ("done", "cancel"):
            break
        time.sleep(0.5)
    else:
        print(f"  [경고] 체결 대기 시간 초과 (상태: {info.state})")
        return BuyResult(round=r, spent=ZERO, volume=ZERO, success=False)

    if info.state == "done" and info.trades:
        spent = sum((Decimal(t.funds) for t in info.trades if t.funds), ZERO)
        volume = sum((Decimal(t.volume) for t in info.trades if t.volume), ZERO)
        avg_price = spent / volume if volume else ZERO
        print(f"  체결 금액: {spent:>14,.0f} KRW")
        print(f"  체결 수량: {volume:.8f}")
        print(f"  체결 단가: {avg_price:>14,.0f} KRW")
        return BuyResult(round=r, spent=spent, volume=volume, success=True)

    print(f"  체결 상태: {info.state}")
    return BuyResult(round=r, spent=ZERO, volume=ZERO, success=False)


# ---------------------------------------------------------------------------
# 3. 매수 결과 요약
# ---------------------------------------------------------------------------


def show_summary(results: list[BuyResult]) -> None:
    """DCA 매수 결과를 요약한다."""
    _divider("3. 매수 결과 요약")

    if not results:
        print("  결과 없음 (Dry run 모드)")
        return

    successes = [r for r in results if r.success]
    failures = [r for r in results if not r.success]

    if successes:
        total_spent = sum(r.spent for r in successes)
        total_volume = sum(r.volume for r in successes)
        avg_price = total_spent / total_volume if total_volume else ZERO

        print(f"  성공 횟수:     {len(successes)}/{len(results)}")
        print(f"  총 매수금액:   {total_spent:>14,.0f} KRW")
        print(f"  총 매수수량:   {total_volume:.8f}")
        print(f"  평균 매수단가: {avg_price:>14,.0f} KRW")
    else:
        print("  성공한 매수가 없습니다.")

    if failures:
        print(f"  실패 횟수:     {len(failures)}")


# ---------------------------------------------------------------------------
# 실행
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    client = Upbit()

    setup(client)

    results = execute_dca(client)

    show_summary(results)

    print(f"\n{'=' * 60}")
    print("  DCA 시나리오 완료")
    print(f"{'=' * 60}")
    print("\n  ※ 이 예제는 교육 목적으로 작성되었습니다.")
    print("    실제 투자에 사용할 경우 발생하는 손실에 대해 책임지지 않습니다.")
