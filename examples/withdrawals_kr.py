"""출금 관리 시나리오.

업비트 Exchange API를 사용하여 출금 관리 기능을 확인하는 예제입니다.
  - 출금 허용 주소 목록 조회
  - 입출금 서비스 상태 확인
  - 출금 가능 정보 조회
  - 출금 내역 조회 (목록/개별)
  - 디지털 자산 출금 / 원화 출금

Dry run (기본):
    출금 관련 정보 조회만 수행합니다.
    동작 확인용으로 바로 실행할 수 있습니다.

실제 실행 (DRY_RUN=false):
    출금 가능 정보를 출력하지만, 실제 출금은 실행하지 않습니다.
    실제 출금을 원하면 코드 내 주소/금액을 직접 수정한 뒤 실행하세요.

    주의: 출금은 비가역적입니다. 잘못된 주소로 출금하면 자산을 잃을 수 있습니다.

실행:
    # Dry run (기본) — 조회만
    UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/withdrawals_kr.py

    # 실제 실행 — 출금 가능 정보 표시 (실제 출금은 코드 수정 필요)
    DRY_RUN=false UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/withdrawals_kr.py
"""

from __future__ import annotations

import os
from decimal import Decimal

from upbit import Upbit

# ---------------------------------------------------------------------------
# 설정값
# ---------------------------------------------------------------------------

# DRY_RUN=false 로 설정하면 실제 쓰기 작업 실행
DRY_RUN = os.environ.get("DRY_RUN", "true").lower() != "false"


def _divider(title: str) -> None:
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}")


# ---------------------------------------------------------------------------
# 1. 출금 허용 주소 목록 조회
# ---------------------------------------------------------------------------


def list_withdrawal_addresses(client: Upbit) -> None:
    _divider("1. 출금 허용 주소 목록")

    addresses = client.withdraws.list_coin_addresses()
    if not addresses:
        print("  등록된 출금 주소가 없습니다.")
        print("  업비트 웹에서 출금 허용 주소를 먼저 등록해주세요.")
        return

    print(f"  {'통화':<8} {'네트워크':<8} {'거래소':<12} {'주소'}")
    print(f"  {'-' * 60}")
    for addr in addresses[:10]:
        exchange = addr.exchange_name or "-"
        print(f"  {addr.currency:<8} {addr.net_type:<8} {exchange:<12} {addr.withdraw_address}")


# ---------------------------------------------------------------------------
# 2. 입출금 서비스 상태 확인
# ---------------------------------------------------------------------------


def check_wallet_status(client: Upbit) -> None:
    _divider("2. 입출금 서비스 상태")

    wallets = client.wallet_status.list()

    # BTC, ETH, USDT 주요 자산만 필터링
    target_currencies = {"BTC", "ETH", "USDT"}
    filtered = [w for w in wallets if w.currency in target_currencies]

    print(f"  전체 지갑 수: {len(wallets)}")
    print(f"\n  {'통화':<8} {'네트워크':<10} {'상태':<12} {'블록 상태'}")
    print(f"  {'-' * 48}")
    for w in filtered:
        print(f"  {w.currency:<8} {w.net_type:<10} {w.wallet_state:<12} {w.block_state}")


# ---------------------------------------------------------------------------
# 3. 출금 가능 정보 조회
# ---------------------------------------------------------------------------


def check_withdrawal_chance(client: Upbit, currency: str = "BTC", net_type: str = "BTC") -> None:
    _divider(f"3. {currency} 출금 가능 정보")

    chance = client.withdraws.retrieve_chance(currency=currency, net_type=net_type)
    print(f"  보유 수량:     {chance.account.balance}")
    print(f"  출금 수수료:   {chance.currency.withdraw_fee}")
    print(f"  최소 출금금액: {chance.withdraw_limit.minimum}")
    print(f"  1일 잔여한도:  {chance.withdraw_limit.remaining_daily_fiat} {chance.withdraw_limit.fiat_currency}")


# ---------------------------------------------------------------------------
# 4. 출금 내역 조회
# ---------------------------------------------------------------------------


def list_withdrawals(client: Upbit) -> None:
    _divider("4. 출금 내역 조회")

    withdrawals = client.withdraws.list(limit=5)
    if not withdrawals:
        print("  출금 내역이 없습니다.")
        return

    print(f"  {'UUID':>10} {'통화':<6} {'금액':>14} {'상태':<12}")
    print(f"  {'-' * 50}")
    for w in withdrawals:
        print(f"  {w.uuid[:8]}... {w.currency:<6} {w.amount:>14} {w.state:<12}")


# ---------------------------------------------------------------------------
# 5. 개별 출금 조회
# ---------------------------------------------------------------------------


def retrieve_withdrawal(client: Upbit) -> None:
    _divider("5. 개별 출금 조회")

    try:
        withdrawal = client.withdraws.retrieve()
        print(f"  UUID:   {withdrawal.uuid}")
        print(f"  통화:   {withdrawal.currency}")
        print(f"  금액:   {withdrawal.amount}")
        print(f"  상태:   {withdrawal.state}")
        if withdrawal.txid:
            print(f"  TxID:   {withdrawal.txid}")
    except Exception as e:
        print(f"  출금 조회 실패 (출금 내역이 없을 수 있음): {e}")


# ---------------------------------------------------------------------------
# 6. 디지털 자산 출금
# ---------------------------------------------------------------------------


def withdraw_coin(
    client: Upbit,
    currency: str = "USDT",
    net_type: str = "TRX",
    amount: str = "13.241",
    address: str = "<your_withdrawal_address>",
) -> None:
    _divider("6. 디지털 자산 출금")

    print(f"  통화:     {currency}")
    print(f"  네트워크: {net_type}")
    print(f"  금액:     {amount}")
    print(f"  주소:     {address}")

    if DRY_RUN:
        print("\n  [건너뜀] Dry run 모드이므로 실제 출금을 생략합니다.")
        return

    if address.startswith("<"):
        print("\n  [건너뜀] 출금 주소가 설정되지 않았습니다.")
        print("  코드에서 address 값을 실제 출금 주소로 변경한 뒤 실행하세요.")
        return

    result = client.withdraws.create_withdrawal(
        currency=currency,
        net_type=net_type,
        amount=amount,
        address=address,
        transaction_type="default",
    )
    print(f"\n  출금 UUID: {result.uuid}")
    print(f"  상태:      {result.state}")


# ---------------------------------------------------------------------------
# 7. 원화(KRW) 출금
# ---------------------------------------------------------------------------


def withdraw_krw(client: Upbit, amount: str = "10000") -> None:
    _divider("7. 원화(KRW) 출금")

    print(f"  출금 금액: {Decimal(amount):,.0f} KRW")

    if DRY_RUN:
        print("\n  [건너뜀] Dry run 모드이므로 실제 출금을 생략합니다.")
        return

    result = client.withdraws.create_krw_withdrawal(
        amount=amount,
        two_factor_type="kakao",
    )
    print(f"\n  출금 UUID: {result.uuid}")
    print(f"  상태:      {result.state}")


# ---------------------------------------------------------------------------
# 실행
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    client = Upbit()

    list_withdrawal_addresses(client)
    check_wallet_status(client)
    check_withdrawal_chance(client)
    list_withdrawals(client)
    retrieve_withdrawal(client)
    withdraw_coin(client)
    withdraw_krw(client)

    print(f"\n{'=' * 60}")
    print("  출금 관리 시나리오 완료")
    print(f"{'=' * 60}")
    print("\n  ※ 이 예제는 교육 목적으로 작성되었습니다.")
    print("    실제 투자에 사용할 경우 발생하는 손실에 대해 책임지지 않습니다.")
