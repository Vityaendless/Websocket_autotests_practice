class ChannelTypes:
    ORDER_BOOK = "order_book"
    LIVE_TRADES = "live_trades"
    LIVE_ORDERS = "live_orders"
    DETAIL_ORDER_BOOK = "detail_order_book"
    DIFF_ORDER_BOOK = "diff_order_book"
    FUNDING_RATE = "funding_rate"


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
