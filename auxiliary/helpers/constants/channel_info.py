class ChannelTypes:
    ORDER_BOOK = "order_book"
    LIVE_TRADES = "live_trades"
    LIVE_ORDERS = "live_orders"
    DETAIL_ORDER_BOOK = "detail_order_book"
    DIFF_ORDER_BOOK = "diff_order_book"
    FUNDING_RATE = "funding_rate"


class EventStatus:
    SUCCESS_SUBSCRIPTION = "bts:subscription_succeeded"
    ERROR = "bts:error"


class EventName:
    SUBSCRIBE = "bts:subscribe"


class DataMessage:
    INCORRECT_JSON = "Incorrect JSON format."
    BAD_SUBSCRIPTION = "Bad subscription string."
    INVALID_CHANNEL = "Invalid channel provided."
