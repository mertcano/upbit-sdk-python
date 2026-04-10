"""입금 관리 시나리오.

업비트 Exchange API를 사용하여 입금 관리 기능을 확인하는 예제입니다.
  - 입금 주소 목록 조회
  - 입금 주소 조회 / 생성
  - 입금 가능 정보 조회
  - 입금 내역 조회 (목록/개별)
  - 트래블룰 지원 거래소 목록 조회
  - 트래블룰 검증 (입금 UUID 기준)

Dry run (기본):
    입금 관련 정보 조회만 수행합니다.
    동작 확인용으로 바로 실행할 수 있습니다.

실제 실행 (DRY_RUN=false):
    입금 주소 생성 및 트래블룰 검증을 실행합니다.
    (트래블룰 검증은 실제 입금 UUID와 거래소 UUID가 필요합니다.)

실행:
    # Dry run (기본) — 조회만
    UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/deposits_kr.py

    # 실제 실행 — 입금 주소 생성 및 트래블룰 검증 포함
    DRY_RUN=false UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/deposits_kr.py
"""

from __future__ import annotations

import os

from upbit import Upbit
from upbit.types import DepositAddress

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
# 1. 입금 주소 목록 조회
# ---------------------------------------------------------------------------


def list_deposit_addresses(client: Upbit) -> None:
    _divider("1. 입금 주소 목록 조회")

    addresses = client.deposits.list_coin_addresses()
    if not addresses:
        print("  등록된 입금 주소가 없습니다.")
        return

    print(f"  {'통화':<8} {'네트워크':<8} {'주소'}")
    print(f"  {'-' * 50}")
    for addr in addresses[:10]:
        deposit_addr = addr.deposit_address or "(미생성)"
        print(f"  {addr.currency:<8} {addr.net_type:<8} {deposit_addr}")


# ---------------------------------------------------------------------------
# 2. 특정 코인 입금 주소 조회
# ---------------------------------------------------------------------------


def retrieve_deposit_address(client: Upbit, currency: str = "BTC", net_type: str = "BTC") -> None:
    _divider(f"2. {currency} 입금 주소 조회")

    try:
        address = client.deposits.retrieve_coin_address(
            currency=currency,
            net_type=net_type,
        )
        if address.deposit_address:
            print(f"  통화:     {address.currency}")
            print(f"  네트워크: {address.net_type}")
            print(f"  주소:     {address.deposit_address}")
            if address.secondary_address:
                print(f"  2차 주소: {address.secondary_address}")
        else:
            print(f"  {currency} 입금 주소가 아직 생성되지 않았습니다.")
    except Exception as e:
        print(f"  입금 주소 조회 실패: {e}")


# ---------------------------------------------------------------------------
# 3. 입금 주소 생성
# ---------------------------------------------------------------------------


def create_deposit_address(client: Upbit, currency: str = "USDT", net_type: str = "TRX") -> None:
    _divider(f"3. {currency}({net_type}) 입금 주소 생성")

    if DRY_RUN:
        print(f"  [건너뜀] Dry run 모드이므로 실제 주소 생성을 생략합니다.")
        print(f"  생성 대상: {currency} ({net_type})")
        return

    try:
        result = client.deposits.create_coin_address(
            currency=currency,
            net_type=net_type,
        )

        if isinstance(result, DepositAddress):
            # 주소가 즉시 반환된 경우
            print(f"  통화:     {result.currency}")
            print(f"  네트워크: {result.net_type}")
            print(f"  주소:     {result.deposit_address}")
            if result.secondary_address:
                print(f"  2차 주소: {result.secondary_address}")
        else:
            # 주소 생성이 비동기로 요청된 경우 (GenerateCoinAddressResponse)
            print(f"  생성 요청 상태: {result.success}")
            print(f"  메시지:         {result.message}")
    except Exception as e:
        print(f"  입금 주소 생성 실패: {e}")


# ---------------------------------------------------------------------------
# 4. 입금 가능 정보 조회
# ---------------------------------------------------------------------------


def retrieve_deposit_chance(client: Upbit, currency: str = "BTC", net_type: str = "BTC") -> None:
    _divider(f"4. {currency} 입금 가능 정보")

    chance = client.deposits.retrieve_chance(
        currency=currency,
        net_type=net_type,
    )
    print(f"  입금 가능:      {'예' if chance.is_deposit_possible else '아니오'}")
    print(f"  최소 입금금액:  {chance.minimum_deposit_amount}")
    print(f"  필요 확인 수:   {chance.minimum_deposit_confirmations}")
    if not chance.is_deposit_possible:
        print(f"  불가 사유:      {chance.deposit_impossible_reason}")


# ---------------------------------------------------------------------------
# 5. 입금 내역 조회
# ---------------------------------------------------------------------------


def list_deposits(client: Upbit) -> None:
    _divider("5. 입금 내역 조회")

    deposits = client.deposits.list(limit=5)
    if not deposits:
        print("  입금 내역이 없습니다.")
        return

    print(f"  {'UUID':>10} {'통화':<6} {'금액':>14} {'상태':<24}")
    print(f"  {'-' * 60}")
    for d in deposits:
        print(f"  {d.uuid[:8]}... {d.currency:<6} {d.amount:>14} {d.state:<24}")


# ---------------------------------------------------------------------------
# 6. 개별 입금 조회 (UUID / TxID)
# ---------------------------------------------------------------------------


def retrieve_deposit(client: Upbit) -> None:
    _divider("6. 개별 입금 조회")

    try:
        deposit = client.deposits.retrieve()
        print(f"  UUID:   {deposit.uuid}")
        print(f"  통화:   {deposit.currency}")
        print(f"  금액:   {deposit.amount}")
        print(f"  상태:   {deposit.state}")
        if deposit.txid:
            print(f"  TxID:   {deposit.txid}")

        # UUID로 동일 건 재조회
        same = client.deposits.retrieve(uuid=deposit.uuid)
        print(f"  UUID 재조회 상태: {same.state}")

        # TxID로 동일 건 재조회
        if deposit.txid:
            same_by_txid = client.deposits.retrieve(txid=deposit.txid, currency=deposit.currency)
            print(f"  TxID 재조회 상태: {same_by_txid.state}")
    except Exception as e:
        print(f"  입금 조회 실패: {e}")


# ---------------------------------------------------------------------------
# 7. 트래블룰 지원 거래소 목록 조회
# ---------------------------------------------------------------------------


def list_travel_rule_vasps(client: Upbit) -> None:
    _divider("7. 트래블룰 지원 거래소 목록")

    vasps = client.travel_rule.list_vasps()
    print(f"  지원 거래소 수: {len(vasps)}\n")

    print(f"  {'거래소명':<20} {'UUID'}")
    print(f"  {'-' * 50}")
    for v in vasps[:10]:
        print(f"  {v.vasp_name:<20} {v.vasp_uuid}")

    if len(vasps) > 10:
        print(f"  ... 외 {len(vasps) - 10}개")


# ---------------------------------------------------------------------------
# 8. 트래블룰 검증
# ---------------------------------------------------------------------------


def verify_travel_rule(client: Upbit, deposit_uuid: str = "<your_deposit_uuid>", vasp_uuid: str = "<deposit_vasp_uuid>") -> None:
    _divider("8. 트래블룰 검증")

    print(f"  Deposit UUID: {deposit_uuid}")
    print(f"  거래소 UUID:   {vasp_uuid}")

    if DRY_RUN:
        print("\n  [건너뜀] Dry run 모드이므로 트래블룰 검증을 생략합니다.")
        return

    if deposit_uuid.startswith("<"):
        print("\n  [건너뜀] 입금 UUID가 설정되지 않았습니다.")
        print("  코드에서 deposit_uuid 값을 실제 입금 UUID로 변경한 뒤 실행하세요.")
        return

    if deposit_uuid.startswith("<"):
        print("\n  [건너뜀] 거래소 UUID가 설정되지 않았습니다.")
        print("  코드에서 vasp_uuid 값을 실제 거래소 UUID로 변경한 뒤 실행하세요.")
        return

    try:
        result = client.travel_rule.verify_deposit_by_uuid(
            deposit_uuid=deposit_uuid,
            vasp_uuid=vasp_uuid,
        )
        print(f"  입금 UUID:    {result.deposit_uuid}")
        print(f"  입금 상태:    {result.deposit_state}")
        print(f"  검증 결과:    {result.verification_result}")
    except Exception as e:
        print(f"  트래블룰 검증 실패: {e}")


# ---------------------------------------------------------------------------
# 실행
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    client = Upbit()

    list_deposit_addresses(client)
    retrieve_deposit_address(client)
    create_deposit_address(client)
    retrieve_deposit_chance(client)
    list_deposits(client)
    retrieve_deposit(client)
    list_travel_rule_vasps(client)
    verify_travel_rule(client)

    print(f"\n{'=' * 60}")
    print("  입금 관리 시나리오 완료")
    print(f"{'=' * 60}")
    print("\n  ※ 이 예제는 교육 목적으로 작성되었습니다.")
    print("    실제 투자에 사용할 경우 발생하는 손실에 대해 책임지지 않습니다.")
