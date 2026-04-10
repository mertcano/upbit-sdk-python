# Accounts

Types:

```python
from upbit.types import AccountListResponse
```

Methods:

- <code title="get /v1/accounts">client.accounts.<a href="./src/upbit/resources/accounts.py">list</a>() -> <a href="./src/upbit/types/account_list_response.py">AccountListResponse</a></code>

# TravelRule

Types:

```python
from upbit.types import VerificationResult, TravelRuleListVaspsResponse
```

Methods:

- <code title="get /v1/travel_rule/vasps">client.travel_rule.<a href="./src/upbit/resources/travel_rule.py">list_vasps</a>() -> <a href="./src/upbit/types/travel_rule_list_vasps_response.py">TravelRuleListVaspsResponse</a></code>
- <code title="post /v1/travel_rule/deposit/txid">client.travel_rule.<a href="./src/upbit/resources/travel_rule.py">verify_deposit_by_txid</a>(\*\*<a href="src/upbit/types/travel_rule_verify_deposit_by_txid_params.py">params</a>) -> <a href="./src/upbit/types/verification_result.py">VerificationResult</a></code>
- <code title="post /v1/travel_rule/deposit/uuid">client.travel_rule.<a href="./src/upbit/resources/travel_rule.py">verify_deposit_by_uuid</a>(\*\*<a href="src/upbit/types/travel_rule_verify_deposit_by_uuid_params.py">params</a>) -> <a href="./src/upbit/types/verification_result.py">VerificationResult</a></code>

# WalletStatus

Types:

```python
from upbit.types import WalletStatusListResponse
```

Methods:

- <code title="get /v1/status/wallet">client.wallet_status.<a href="./src/upbit/resources/wallet_status.py">list</a>() -> <a href="./src/upbit/types/wallet_status_list_response.py">WalletStatusListResponse</a></code>

# APIKeys

Types:

```python
from upbit.types import APIKeyListResponse
```

Methods:

- <code title="get /v1/api_keys">client.api_keys.<a href="./src/upbit/resources/api_keys.py">list</a>() -> <a href="./src/upbit/types/api_key_list_response.py">APIKeyListResponse</a></code>

# Orders

Types:

```python
from upbit.types import (
    BatchCancelResult,
    ClosedOrderState,
    OpenOrderState,
    OrdTypeEnum,
    Order,
    SideEnum,
    SmpTypeEnum,
    TimeInForceEnum,
    OrderListByUuidsResponse,
    OrderListClosedResponse,
    OrderRetrieveChanceResponse,
)
```

Methods:

- <code title="post /v1/orders">client.orders.<a href="./src/upbit/resources/orders.py">create</a>(\*\*<a href="src/upbit/types/order_create_params.py">params</a>) -> <a href="./src/upbit/types/order.py">Order</a></code>
- <code title="get /v1/order">client.orders.<a href="./src/upbit/resources/orders.py">retrieve</a>(\*\*<a href="src/upbit/types/order_retrieve_params.py">params</a>) -> <a href="./src/upbit/types/order.py">Order</a></code>
- <code title="delete /v1/order">client.orders.<a href="./src/upbit/resources/orders.py">cancel</a>(\*\*<a href="src/upbit/types/order_cancel_params.py">params</a>) -> <a href="./src/upbit/types/order.py">Order</a></code>
- <code title="post /v1/orders/cancel_and_new">client.orders.<a href="./src/upbit/resources/orders.py">cancel_and_new</a>(\*\*<a href="src/upbit/types/order_cancel_and_new_params.py">params</a>) -> <a href="./src/upbit/types/order.py">Order</a></code>
- <code title="delete /v1/orders/uuids">client.orders.<a href="./src/upbit/resources/orders.py">cancel_by_uuids</a>(\*\*<a href="src/upbit/types/order_cancel_by_uuids_params.py">params</a>) -> <a href="./src/upbit/types/batch_cancel_result.py">BatchCancelResult</a></code>
- <code title="delete /v1/orders/open">client.orders.<a href="./src/upbit/resources/orders.py">cancel_open</a>(\*\*<a href="src/upbit/types/order_cancel_open_params.py">params</a>) -> <a href="./src/upbit/types/batch_cancel_result.py">BatchCancelResult</a></code>
- <code title="get /v1/orders/uuids">client.orders.<a href="./src/upbit/resources/orders.py">list_by_uuids</a>(\*\*<a href="src/upbit/types/order_list_by_uuids_params.py">params</a>) -> <a href="./src/upbit/types/order_list_by_uuids_response.py">OrderListByUuidsResponse</a></code>
- <code title="get /v1/orders/closed">client.orders.<a href="./src/upbit/resources/orders.py">list_closed</a>(\*\*<a href="src/upbit/types/order_list_closed_params.py">params</a>) -> <a href="./src/upbit/types/order_list_closed_response.py">OrderListClosedResponse</a></code>
- <code title="get /v1/orders/open">client.orders.<a href="./src/upbit/resources/orders.py">list_open</a>(\*\*<a href="src/upbit/types/order_list_open_params.py">params</a>) -> <a href="./src/upbit/types/order.py">SyncPageNumberPage[Order]</a></code>
- <code title="get /v1/orders/chance">client.orders.<a href="./src/upbit/resources/orders.py">retrieve_chance</a>(\*\*<a href="src/upbit/types/order_retrieve_chance_params.py">params</a>) -> <a href="./src/upbit/types/order_retrieve_chance_response.py">OrderRetrieveChanceResponse</a></code>
- <code title="post /v1/orders/test">client.orders.<a href="./src/upbit/resources/orders.py">test_create</a>(\*\*<a href="src/upbit/types/order_test_create_params.py">params</a>) -> <a href="./src/upbit/types/order.py">Order</a></code>

# Withdraws

Types:

```python
from upbit.types import (
    Withdraw,
    WithdrawCreateKrwWithdrawalResponse,
    WithdrawListCoinAddressesResponse,
    WithdrawRetrieveChanceResponse,
)
```

Methods:

- <code title="get /v1/withdraw">client.withdraws.<a href="./src/upbit/resources/withdraws.py">retrieve</a>(\*\*<a href="src/upbit/types/withdraw_retrieve_params.py">params</a>) -> <a href="./src/upbit/types/withdraw.py">Withdraw</a></code>
- <code title="get /v1/withdraws">client.withdraws.<a href="./src/upbit/resources/withdraws.py">list</a>(\*\*<a href="src/upbit/types/withdraw_list_params.py">params</a>) -> <a href="./src/upbit/types/withdraw.py">SyncUuidCursorIDPage[Withdraw]</a></code>
- <code title="delete /v1/withdraws/coin">client.withdraws.<a href="./src/upbit/resources/withdraws.py">cancel_withdrawal</a>(\*\*<a href="src/upbit/types/withdraw_cancel_withdrawal_params.py">params</a>) -> <a href="./src/upbit/types/withdraw.py">Withdraw</a></code>
- <code title="post /v1/withdraws/krw">client.withdraws.<a href="./src/upbit/resources/withdraws.py">create_krw_withdrawal</a>(\*\*<a href="src/upbit/types/withdraw_create_krw_withdrawal_params.py">params</a>) -> <a href="./src/upbit/types/withdraw_create_krw_withdrawal_response.py">WithdrawCreateKrwWithdrawalResponse</a></code>
- <code title="post /v1/withdraws/coin">client.withdraws.<a href="./src/upbit/resources/withdraws.py">create_withdrawal</a>(\*\*<a href="src/upbit/types/withdraw_create_withdrawal_params.py">params</a>) -> <a href="./src/upbit/types/withdraw.py">Withdraw</a></code>
- <code title="get /v1/withdraws/coin_addresses">client.withdraws.<a href="./src/upbit/resources/withdraws.py">list_coin_addresses</a>() -> <a href="./src/upbit/types/withdraw_list_coin_addresses_response.py">WithdrawListCoinAddressesResponse</a></code>
- <code title="get /v1/withdraws/chance">client.withdraws.<a href="./src/upbit/resources/withdraws.py">retrieve_chance</a>(\*\*<a href="src/upbit/types/withdraw_retrieve_chance_params.py">params</a>) -> <a href="./src/upbit/types/withdraw_retrieve_chance_response.py">WithdrawRetrieveChanceResponse</a></code>

# Deposits

Types:

```python
from upbit.types import (
    Deposit,
    DepositAddress,
    DepositCreateCoinAddressResponse,
    DepositListCoinAddressesResponse,
    DepositRetrieveChanceResponse,
)
```

Methods:

- <code title="get /v1/deposit">client.deposits.<a href="./src/upbit/resources/deposits.py">retrieve</a>(\*\*<a href="src/upbit/types/deposit_retrieve_params.py">params</a>) -> <a href="./src/upbit/types/deposit.py">Deposit</a></code>
- <code title="get /v1/deposits">client.deposits.<a href="./src/upbit/resources/deposits.py">list</a>(\*\*<a href="src/upbit/types/deposit_list_params.py">params</a>) -> <a href="./src/upbit/types/deposit.py">SyncUuidCursorIDPage[Deposit]</a></code>
- <code title="post /v1/deposits/generate_coin_address">client.deposits.<a href="./src/upbit/resources/deposits.py">create_coin_address</a>(\*\*<a href="src/upbit/types/deposit_create_coin_address_params.py">params</a>) -> <a href="./src/upbit/types/deposit_create_coin_address_response.py">DepositCreateCoinAddressResponse</a></code>
- <code title="post /v1/deposits/krw">client.deposits.<a href="./src/upbit/resources/deposits.py">deposit_krw</a>(\*\*<a href="src/upbit/types/deposit_deposit_krw_params.py">params</a>) -> <a href="./src/upbit/types/deposit.py">Deposit</a></code>
- <code title="get /v1/deposits/coin_addresses">client.deposits.<a href="./src/upbit/resources/deposits.py">list_coin_addresses</a>() -> <a href="./src/upbit/types/deposit_list_coin_addresses_response.py">DepositListCoinAddressesResponse</a></code>
- <code title="get /v1/deposits/chance/coin">client.deposits.<a href="./src/upbit/resources/deposits.py">retrieve_chance</a>(\*\*<a href="src/upbit/types/deposit_retrieve_chance_params.py">params</a>) -> <a href="./src/upbit/types/deposit_retrieve_chance_response.py">DepositRetrieveChanceResponse</a></code>
- <code title="get /v1/deposits/coin_address">client.deposits.<a href="./src/upbit/resources/deposits.py">retrieve_coin_address</a>(\*\*<a href="src/upbit/types/deposit_retrieve_coin_address_params.py">params</a>) -> <a href="./src/upbit/types/deposit_address.py">DepositAddress</a></code>

# TradingPairs

Types:

```python
from upbit.types import TradingPairListResponse
```

Methods:

- <code title="get /v1/market/all">client.trading_pairs.<a href="./src/upbit/resources/trading_pairs.py">list</a>(\*\*<a href="src/upbit/types/trading_pair_list_params.py">params</a>) -> <a href="./src/upbit/types/trading_pair_list_response.py">TradingPairListResponse</a></code>

# Tickers

Types:

```python
from upbit.types import (
    Ticker,
    TickerListByQuoteCurrenciesResponse,
    TickerListByTradingPairsResponse,
)
```

Methods:

- <code title="get /v1/ticker/all">client.tickers.<a href="./src/upbit/resources/tickers.py">list_by_quote_currencies</a>(\*\*<a href="src/upbit/types/ticker_list_by_quote_currencies_params.py">params</a>) -> <a href="./src/upbit/types/ticker_list_by_quote_currencies_response.py">TickerListByQuoteCurrenciesResponse</a></code>
- <code title="get /v1/ticker">client.tickers.<a href="./src/upbit/resources/tickers.py">list_by_trading_pairs</a>(\*\*<a href="src/upbit/types/ticker_list_by_trading_pairs_params.py">params</a>) -> <a href="./src/upbit/types/ticker_list_by_trading_pairs_response.py">TickerListByTradingPairsResponse</a></code>

# Orderbooks

Types:

```python
from upbit.types import OrderbookListResponse, OrderbookListInstrumentsResponse
```

Methods:

- <code title="get /v1/orderbook">client.orderbooks.<a href="./src/upbit/resources/orderbooks.py">list</a>(\*\*<a href="src/upbit/types/orderbook_list_params.py">params</a>) -> <a href="./src/upbit/types/orderbook_list_response.py">OrderbookListResponse</a></code>
- <code title="get /v1/orderbook/instruments">client.orderbooks.<a href="./src/upbit/resources/orderbooks.py">list_instruments</a>(\*\*<a href="src/upbit/types/orderbook_list_instruments_params.py">params</a>) -> <a href="./src/upbit/types/orderbook_list_instruments_response.py">OrderbookListInstrumentsResponse</a></code>

# Trades

Types:

```python
from upbit.types import TradeListResponse
```

Methods:

- <code title="get /v1/trades/ticks">client.trades.<a href="./src/upbit/resources/trades.py">list</a>(\*\*<a href="src/upbit/types/trade_list_params.py">params</a>) -> <a href="./src/upbit/types/trade_list_response.py">TradeListResponse</a></code>

# Candles

Types:

```python
from upbit.types import (
    Candle,
    CandlePeriod,
    CandleListDaysResponse,
    CandleListMinutesResponse,
    CandleListMonthsResponse,
    CandleListSecondsResponse,
    CandleListWeeksResponse,
    CandleListYearsResponse,
)
```

Methods:

- <code title="get /v1/candles/days">client.candles.<a href="./src/upbit/resources/candles.py">list_days</a>(\*\*<a href="src/upbit/types/candle_list_days_params.py">params</a>) -> <a href="./src/upbit/types/candle_list_days_response.py">CandleListDaysResponse</a></code>
- <code title="get /v1/candles/minutes/{unit}">client.candles.<a href="./src/upbit/resources/candles.py">list_minutes</a>(unit, \*\*<a href="src/upbit/types/candle_list_minutes_params.py">params</a>) -> <a href="./src/upbit/types/candle_list_minutes_response.py">CandleListMinutesResponse</a></code>
- <code title="get /v1/candles/months">client.candles.<a href="./src/upbit/resources/candles.py">list_months</a>(\*\*<a href="src/upbit/types/candle_list_months_params.py">params</a>) -> <a href="./src/upbit/types/candle_list_months_response.py">CandleListMonthsResponse</a></code>
- <code title="get /v1/candles/seconds">client.candles.<a href="./src/upbit/resources/candles.py">list_seconds</a>(\*\*<a href="src/upbit/types/candle_list_seconds_params.py">params</a>) -> <a href="./src/upbit/types/candle_list_seconds_response.py">CandleListSecondsResponse</a></code>
- <code title="get /v1/candles/weeks">client.candles.<a href="./src/upbit/resources/candles.py">list_weeks</a>(\*\*<a href="src/upbit/types/candle_list_weeks_params.py">params</a>) -> <a href="./src/upbit/types/candle_list_weeks_response.py">CandleListWeeksResponse</a></code>
- <code title="get /v1/candles/years">client.candles.<a href="./src/upbit/resources/candles.py">list_years</a>(\*\*<a href="src/upbit/types/candle_list_years_params.py">params</a>) -> <a href="./src/upbit/types/candle_list_years_response.py">CandleListYearsResponse</a></code>

# WsPublic

Types:

```python
from upbit.types import ConnectPublicClientEvent, ConnectPublicServerEvent
```

# WsPrivate

Types:

```python
from upbit.types import ConnectPrivateClientEvent, ConnectPrivateServerEvent
```
