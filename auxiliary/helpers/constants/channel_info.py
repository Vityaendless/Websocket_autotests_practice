class ChannelTypes:
    ORDER_BOOK = "order_book"
    LIVE_TRADES = "live_trades"
    LIVE_ORDERS = "live_orders"
    DETAIL_ORDER_BOOK = "detail_order_book"
    DIFF_ORDER_BOOK = "diff_order_book"
    FUNDING_RATE = "funding_rate"


TYPES_OF_CHANNELS = [ChannelTypes.ORDER_BOOK, ChannelTypes.LIVE_TRADES, ChannelTypes.LIVE_ORDERS,
                     ChannelTypes.DETAIL_ORDER_BOOK, ChannelTypes.DIFF_ORDER_BOOK, ChannelTypes.FUNDING_RATE]


class EventStatus:
    SUCCESS_SUBSCRIPTION = "bts:subscription_succeeded"
    SUCCESS_UNSUBSCRIPTION = "bts:unsubscription_succeeded"
    ERROR = "bts:error"
    HEARTBEAT = "bts:heartbeat"


class EventName:
    SUBSCRIBE = "bts:subscribe"
    UNSUBSCRIBE = "bts:unsubscribe"
    HEARTBEAT = "bts:heartbeat"


class DataMessage:
    INCORRECT_JSON = "Incorrect JSON format."
    BAD_SUBSCRIPTION = "Bad subscription string."
    INVALID_CHANNEL = "Invalid channel provided."
