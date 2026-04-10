"""지표 산출 시나리오.

업비트 Quotation API 응답을 활용하여 투자 지표를 산출하는 예제입니다.
  - 24시간 누적 거래대금 상위 5개 페어
  - RSI(상대강도지수) 산출

Quotation API는 인증이 필요하지 않습니다.

실행:
    uv run examples/indicators_kr.py
"""

from __future__ import annotations

from decimal import ROUND_DOWN, Decimal

from upbit import Upbit


def _divider(title: str) -> None:
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}")


# ---------------------------------------------------------------------------
# 1. 24시간 누적 거래대금 상위 5개 페어
# ---------------------------------------------------------------------------


def top5_by_trade_volume(client: Upbit) -> None:
    _divider("1. 24시간 누적 거래대금 상위 5개 (KRW 마켓)")

    # KRW 마켓 전체 티커 조회
    tickers = client.tickers.list_by_quote_currencies(quote_currencies="KRW")

    # 거래대금 내림차순 정렬
    top5 = sorted(
        tickers,
        key=lambda t: Decimal(t.acc_trade_price_24h),
        reverse=True,
    )[:5]

    def _fmt_kor(value: Decimal) -> str:
        if value >= 1_0000_0000_0000:
            return f"약 {value / 1_0000_0000_0000:,.1f}조"
        if value >= 1_0000_0000:
            return f"약 {value / 1_0000_0000:,.0f}억"
        return f"{value:,.0f}"

    print(f"  {'마켓':<12} {'현재가':>14} {'24h 거래대금':>18}  단위")
    print(f"  {'-' * 60}")
    for t in top5:
        price = Decimal(t.trade_price)
        acc = Decimal(t.acc_trade_price_24h)
        print(
            f"  {t.market:<12}"
            f" {price:>14,.0f}"
            f" {acc:>18,.0f}"
            f"  ({_fmt_kor(acc)})"
        )


# ---------------------------------------------------------------------------
# 2. RSI(상대강도지수) 산출
# ---------------------------------------------------------------------------


def calculate_rsi(client: Upbit, market: str = "KRW-BTC", period: int = 14) -> None:
    _divider(f"2. RSI 지표 산출 ({market}, {period}일)")

    # 일봉 데이터 200개 조회 (최신순 → 오름차순 정렬)
    candles = client.candles.list_days(market=market, count=200)
    candles = candles[::-1]

    if len(candles) < period:
        print(f"  오류: 최소 {period}개의 캔들이 필요합니다 (현재 {len(candles)}개)")
        return

    # 상승/하락폭 분리
    ZERO = Decimal(0)
    gains: list[Decimal] = []
    losses: list[Decimal] = []
    for c in candles:
        change = Decimal(c.change_price)
        gains.append(change if change > 0 else ZERO)
        losses.append(abs(change) if change < 0 else ZERO)

    # 초기 평균 상승/하락폭 (SMA)
    au: Decimal = sum(gains[:period], ZERO) / period
    ad: Decimal = sum(losses[:period], ZERO) / period

    # 지수이동평균 방식으로 누적 갱신
    for i in range(period, len(gains)):
        au = (au * (period - 1) + gains[i]) / period
        ad = (ad * (period - 1) + losses[i]) / period

    # RS & RSI 계산
    PREC = Decimal("1e-4")
    if ad == 0:
        rs_str = "INF"
        rsi_val = Decimal(100)
    else:
        rs_val: Decimal = au / ad
        rsi_val = Decimal(100) - (Decimal(100) / (Decimal(1) + rs_val))
        rs_str = str(rs_val.quantize(PREC, rounding=ROUND_DOWN))

    au_str = str(au.quantize(PREC, rounding=ROUND_DOWN))
    ad_str = str(ad.quantize(PREC, rounding=ROUND_DOWN))
    rsi_str = str(rsi_val.quantize(PREC, rounding=ROUND_DOWN))

    print(f"  데이터 기간: {candles[0].candle_date_time_kst[:10]} ~ {candles[-1].candle_date_time_kst[:10]}")
    print(f"  사용 캔들 수: {len(candles)}개")
    print()
    print(f"  AU (평균 상승폭): {au_str}")
    print(f"  AD (평균 하락폭): {ad_str}")
    print(f"  RS (상대강도):    {rs_str}")
    print(f"  RSI:              {rsi_str}")
    print()

    # 해석
    rsi = Decimal(rsi_str)
    if rsi >= 70:
        print("  해석: 과매수 구간 (RSI >= 70)")
    elif rsi <= 30:
        print("  해석: 과매도 구간 (RSI <= 30)")
    else:
        print("  해석: 중립 구간 (30 < RSI < 70)")

    print()
    print("  * RSI는 보조 지표이며 매매 판단의 절대 근거로 사용할 수 없습니다.")


# ---------------------------------------------------------------------------
# 실행
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    client = Upbit()

    top5_by_trade_volume(client)
    calculate_rsi(client)

    print(f"\n{'=' * 60}")
    print("  지표 산출 시나리오 완료")
    print(f"{'=' * 60}")
    print("\n  ※ 이 예제는 교육 목적으로 작성되었습니다.")
    print("    실제 투자에 사용할 경우 발생하는 손실에 대해 책임지지 않습니다.")
