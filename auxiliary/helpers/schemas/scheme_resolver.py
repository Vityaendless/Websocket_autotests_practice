from auxiliary.helpers.constants.channel_info import ChannelTypes
from .data_schemas import (OrderBookDataSchema, LiveTradesDataSchema, LiveOrdersDataSchema, DetailOrderBookDataSchema,
                           DiffOrderBookDataSchema, FundingRateDataSchema)
from .succeeded_schemas import SucceededSchema
from .wrong_json_schema import WrongJsonSchema
from .heartbeat_schema import HeartbeatSuccessSchema


success_schema = SucceededSchema()
wrong_json_schema = WrongJsonSchema()
heartbeat_success_schema = HeartbeatSuccessSchema()

common_schemas = {
    "success_schema": success_schema.get_schema(),
    "wrong_json_schema": wrong_json_schema.get_schema(),
    "heartbeat_success_schema": heartbeat_success_schema.get_schema()
}


class SchemaResolver:
    @staticmethod
    def get_scheme_by_channel_type(c_type):
        match c_type:
            case ChannelTypes.ORDER_BOOK:
                scheme = OrderBookDataSchema().get_schema()
            case ChannelTypes.LIVE_TRADES:
                scheme = LiveTradesDataSchema().get_schema()
            case ChannelTypes.LIVE_ORDERS:
                scheme = LiveOrdersDataSchema().get_schema()
            case ChannelTypes.DETAIL_ORDER_BOOK:
                scheme = DetailOrderBookDataSchema().get_schema()
            case ChannelTypes.DIFF_ORDER_BOOK:
                scheme = DiffOrderBookDataSchema().get_schema()
            case ChannelTypes.FUNDING_RATE:
                scheme = FundingRateDataSchema().get_schema()
            case _:
                scheme = ""
        return scheme
