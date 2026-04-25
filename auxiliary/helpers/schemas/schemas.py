from .subscription_succeeded_schemas import SubscribitionSucceededSchema as SubscribeSS
from .subscription_data_schemas import (SubscribitionOrderBookDataSchema as SubscribeOBDS,
                                        SubscribitionLiveTradesDataSchema as SubscribeLTDS,
                                        SubscribitionLiveOrdersDataSchema as SubscribeLODS,
                                        SubscribitionDetailOrderBookDataSchema as SubscribeDOBS,
                                        SubscribitionDiffOrderBookDataSchema as SubscribeDiffOBS,
                                        SubscribitionFundingRateDataSchema as SubscribeFRS,
                                        )
from .wrong_json_schema import WrongJsonSchema
from .heartbeat_schema import HeartbeatSuccessSchema


success_subscribe_schema = SubscribeSS()
subscribe_order_book_data_schema = SubscribeOBDS()
subscribe_live_trades_data_schema = SubscribeLTDS()
subscribe_live_orders_data_schema = SubscribeLODS()
subscribe_detail_order_book_data_schema = SubscribeDOBS()
subscribe_diff_order_book_data_schema = SubscribeDiffOBS()
subscribe_funding_rate_data_schema = SubscribeFRS()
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
