"""시세 조회 시나리오.

업비트 Quotation API를 사용하여 시세 정보를 조회하는 예제입니다.
  - 페어 목록 조회
  - 현재가(Ticker) 조회 (개별/복수/마켓 단위)
  - 캔들(OHLCV) 조회 (분/일/주/월봉, to 파라미터)
  - 최근 체결 내역 조회 (days_ago 포함)
  - 호가(Orderbook) 조회
  - WebSocket 실시간 시세 구독 (현재가/호가/캔들)

Quotation API는 인증이 필요하지 않습니다.

실행:
    uv run examples/quotation_kr.py
"""

from __future__ import annotations

from decimal import Decimal

from upbit import Upbit
from upbit.types.connect_public_server_event import Ticker, Orderbook, WsCandleResponse


def _divider(title: str) -> None:
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}")


# ---------------------------------------------------------------------------
# 1. 페어 목록 조회
# ---------------------------------------------------------------------------


def list_markets(client: Upbit) -> None:
    _divider("1. 페어 목록 조회")

    markets = client.trading_pairs.list()
    print(f"  전체 페어 수: {len(markets)}\n")

    print(f"  {'마켓':<12} {'한글명':<12} {'영문명'}")
    print(f"  {'-' * 50}")
    for m in markets[:5]:
        print(f"  {m.market:<12} {m.korean_name:<12} {m.english_name}")

    # 유의 종목 필터링 (market_warning == "CAUTION")
    markets_detail = client.trading_pairs.list(is_details=True)
    warnings = [m for m in markets_detail if m.market_warning == "CAUTION"]
    print(f"\n  유의 종목 수: {len(warnings)}")


# ---------------------------------------------------------------------------
# 2. 현재가(Ticker) 조회
# ---------------------------------------------------------------------------


def get_ticker(client: Upbit) -> None:
    _divider("2. 현재가 조회")

    # 단일 페어
    tickers = client.tickers.list_by_trading_pairs(markets="KRW-BTC")
    t = tickers[0]
    print(f"  마켓:         {t.market}")
    print(f"  현재가:       {Decimal(t.trade_price):>14,.0f} KRW")
    print(f"  24h 거래대금: {Decimal(t.acc_trade_price_24h):>14,.0f} KRW")
    print(f"  전일 대비:    {Decimal(t.signed_change_rate):>+.2%}")

    # 여러 페어 동시 조회
    print()
    tickers = client.tickers.list_by_trading_pairs(markets="KRW-BTC,KRW-ETH")
    for t in tickers:
        print(f"  {t.market:<12} 현재가: {Decimal(t.trade_price):>14,.0f}")

    # 마켓 단위(KRW) 전체 조회
    print()
    krw_tickers = client.tickers.list_by_quote_currencies(quote_currencies="KRW")
    print(f"  KRW 마켓 전체 티커 수: {len(krw_tickers)}")


# ---------------------------------------------------------------------------
# 3. 캔들 조회
# ---------------------------------------------------------------------------


def get_candles(client: Upbit) -> None:
    _divider("3. 캔들 조회")

    # 5분봉
    candles = client.candles.list_minutes(
        unit=5,
        market="KRW-BTC",
        count=3,
    )
    print("  [5분봉]")
    print(f"  {'시각(KST)':<22} {'시가':>14} {'종가':>14} {'거래량':>14}")
    print(f"  {'-' * 68}")
    for c in candles:
        print(
            f"  {c.candle_date_time_kst:<22}"
            f" {Decimal(c.opening_price):>14,.0f}"
            f" {Decimal(c.trade_price):>14,.0f}"
            f" {Decimal(c.candle_acc_trade_volume):>14.4f}"
        )

    # to 파라미터로 특정 시간대 조회
    print()
    candles_to = client.candles.list_minutes(
        unit=1,
        market="KRW-BTC",
        to="2025-01-01T00:00:00Z",
        count=1,
    )
    print("  [to 파라미터 — 2025-01-01 이전 1분봉]")
    if candles_to:
        c = candles_to[0]
        print(f"  {c.candle_date_time_kst}  종가: {Decimal(c.trade_price):>14,.0f}")

    # 일봉
    print()
    days = client.candles.list_days(market="KRW-BTC", count=3)
    print("  [일봉]")
    for c in days:
        print(f"  {c.candle_date_time_kst[:10]}  종가: {Decimal(c.trade_price):>14,.0f}")

    # 주봉
    print()
    weeks = client.candles.list_weeks(market="KRW-BTC", count=3)
    print("  [주봉]")
    for c in weeks:
        print(f"  {c.candle_date_time_kst[:10]}  종가: {Decimal(c.trade_price):>14,.0f}")

    # 월봉
    print()
    months = client.candles.list_months(market="KRW-BTC", count=3)
    print("  [월봉]")
    for c in months:
        print(f"  {c.candle_date_time_kst[:10]}  종가: {Decimal(c.trade_price):>14,.0f}")


# ---------------------------------------------------------------------------
# 4. 최근 체결 내역 조회
# ---------------------------------------------------------------------------


def get_trades(client: Upbit) -> None:
    _divider("4. 최근 체결 내역")

    trades = client.trades.list(market="KRW-BTC", count=5)
    print(f"  {'시각(UTC)':<20} {'구분':>4} {'체결가':>14} {'체결량':>14}")
    print(f"  {'-' * 56}")
    for t in trades:
        side = "매수" if t.ask_bid == "BID" else "매도"
        print(
            f"  {t.trade_date_utc} {t.trade_time_utc:<9}"
            f" {side:>4}"
            f" {Decimal(t.trade_price):>14,.0f}"
            f" {Decimal(t.trade_volume):>14.8f}"
        )

    # days_ago 파라미터로 과거 일자 체결 조회 (1~7일 전)
    print()
    trades_ago = client.trades.list(market="KRW-BTC", days_ago=1, count=3)
    print("  [1일 전 체결 내역]")
    for t in trades_ago:
        side = "매수" if t.ask_bid == "BID" else "매도"
        print(f"  {t.trade_date_utc} {t.trade_time_utc:<9} {side:>4} {Decimal(t.trade_price):>14,.0f}")


# ---------------------------------------------------------------------------
# 5. 호가 조회
# ---------------------------------------------------------------------------


def get_orderbook(client: Upbit) -> None:
    _divider("5. 호가 조회")

    orderbooks = client.orderbooks.list(markets="KRW-BTC")
    ob = orderbooks[0]

    print(f"  총 매도 잔량: {Decimal(ob.total_ask_size):.8f}")
    print(f"  총 매수 잔량: {Decimal(ob.total_bid_size):.8f}")
    print()

    print(f"  {'매도호가':>14} {'매도잔량':>14}   {'매수호가':>14} {'매수잔량':>14}")
    print(f"  {'-' * 62}")
    for u in ob.orderbook_units[:5]:
        print(
            f"  {Decimal(u.ask_price):>14,.0f} {Decimal(u.ask_size):>14.8f}"
            f"   {Decimal(u.bid_price):>14,.0f} {Decimal(u.bid_size):>14.8f}"
        )


# ---------------------------------------------------------------------------
# 6. WebSocket 실시간 현재가 구독
# ---------------------------------------------------------------------------


def subscribe_ws_ticker(client: Upbit) -> None:
    _divider("6. WebSocket 실시간 현재가 구독")

    with client.ws_public.connect_public() as ws:
        ws.send(
            [
                {"ticket": "scenario-kr"},
                {"type": "ticker", "codes": ["KRW-BTC"]},
            ]
        )

        print("  실시간 현재가 수신 (3건):")
        for i, event in enumerate(ws):
            assert isinstance(event, Ticker)
            assert event.trade_price is not None and event.signed_change_rate is not None
            print(
                f"  [{i + 1}] {event.code}"
                f"  현재가: {Decimal(event.trade_price):>14,.0f}"
                f"  변동률: {Decimal(event.signed_change_rate):>+.2%}"
            )
            if i >= 2:
                break


# ---------------------------------------------------------------------------
# 7. WebSocket 실시간 호가 구독
# ---------------------------------------------------------------------------


def subscribe_ws_orderbook(client: Upbit) -> None:
    _divider("7. WebSocket 실시간 호가 구독")

    with client.ws_public.connect_public() as ws:
        ws.send(
            [
                {"ticket": "scenario-kr"},
                {"type": "orderbook", "codes": ["KRW-BTC"]},
            ]
        )

        event = ws.recv()
        if not isinstance(event, Orderbook):
            print(f"Unexpected event type: {type(event)}")
            return
        if event.orderbook_units is None or len(event.orderbook_units) == 0:
            print("No orderbook units available")
            return
        best = event.orderbook_units[0]
        if best.ask_price is None or best.bid_price is None:
            print("Price data unavailable")
            return
        print(f"  마켓:       {event.code}")
        print(f"  매도 1호가: {Decimal(best.ask_price):>14,.0f}")
        print(f"  매수 1호가: {Decimal(best.bid_price):>14,.0f}")


# ---------------------------------------------------------------------------
# 8. WebSocket 실시간 캔들 구독
# ---------------------------------------------------------------------------


def subscribe_ws_candle(client: Upbit) -> None:
    _divider("8. WebSocket 실시간 캔들 구독 (1초봉)")

    with client.ws_stream.candle(["KRW-BTC"], interval="1s") as stream:
        for i, event in enumerate(stream):
            if not isinstance(event, WsCandleResponse):
                print(f"Unexpected event type: {type(event)}")
                continue
            if event.opening_price is None or event.trade_price is None:
                print("Price data unavailable")
                continue
            print(
                f"  [{i + 1}] 마켓: {event.code}"
                f"  시가: {Decimal(event.opening_price):>14,.0f}"
                f"  종가: {Decimal(event.trade_price):>14,.0f}"
            )
            if i >= 2:
                break


# ---------------------------------------------------------------------------
# 실행
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    client = Upbit()

    list_markets(client)
    get_ticker(client)
    get_candles(client)
    get_trades(client)
    get_orderbook(client)
    subscribe_ws_ticker(client)
    subscribe_ws_orderbook(client)
    subscribe_ws_candle(client)

    print(f"\n{'=' * 60}")
    print("  시세 조회 시나리오 완료")
    print(f"{'=' * 60}")
    print("\n  ※ 이 예제는 교육 목적으로 작성되었습니다.")
    print("    실제 투자에 사용할 경우 발생하는 손실에 대해 책임지지 않습니다.")
