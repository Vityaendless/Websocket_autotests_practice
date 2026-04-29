from .subscription_succeeded_schemas import SubscribitionSucceededSchema as SubscribeSS
from .data_schemas import (OrderBookDataSchema, LiveTradesDataSchema, LiveOrdersDataSchema, DetailOrderBookDataSchema,
                           DiffOrderBookDataSchema, FundingRateDataSchema)
from .wrong_json_schema import WrongJsonSchema
from .heartbeat_schema import HeartbeatSuccessSchema


success_subscribe_schema = SubscribeSS()
subscribe_order_book_data_schema = OrderBookDataSchema()
subscribe_live_trades_data_schema = LiveTradesDataSchema()
subscribe_live_orders_data_schema = LiveOrdersDataSchema()
subscribe_detail_order_book_data_schema = DetailOrderBookDataSchema()
subscribe_diff_order_book_data_schema = DiffOrderBookDataSchema()
subscribe_funding_rate_data_schema = FundingRateDataSchema()
wrong_json_schema = WrongJsonSchema()
heartbeat_success_schema = HeartbeatSuccessSchema()

schemas = {
    "subscribe_success_schema": success_subscribe_schema.get_schema(),
    "subscribe_order_book_data_schema": subscribe_order_book_data_schema.get_schema(),
    "subscribe_live_trades_data_schema": subscribe_live_trades_data_schema.get_schema(),
    "subscribe_live_orders_data_schema": subscribe_live_orders_data_schema.get_schema(),
    "subscribe_detail_order_book_data_schema": subscribe_detail_order_book_data_schema.get_schema(),
    "subscribe_diff_order_book_data_schema": subscribe_diff_order_book_data_schema.get_schema(),
    "subscribe_funding_rate_data_schema": subscribe_funding_rate_data_schema.get_schema(),
    "wrong_json_schema": wrong_json_schema.get_schema(),
    "heartbeat_success_schema": heartbeat_success_schema.get_schema()
}

