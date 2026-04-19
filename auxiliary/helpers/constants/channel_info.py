class ChannelTypes:
    ORDER_BOOK = "order_book_"
    LIVE_TRADES = "live_trades_"
    LIVE_ORDERS = "live_orders_"


class EventStatus:
    SUCCESS_SUBSCRIPTION = "bts:subscription_succeeded"
    ERROR = "bts:error"


class EventName:
    SUBSCRIBE = "bts:subscribe"


class DataMessage:
    INCORRECT_JSON = "Incorrect JSON format."
    BAD_SUBSCRIPTION = "Bad subscription string."
    INVALID_CHANNEL = "Invalid channel provided."
