from auxiliary.helpers.constants.channel_info import ChannelTypes
from .basic_assertions import BasicAssertions


class EventAssertions:

    @staticmethod
    def check_event_by_type(p, c_type):
        match c_type:
            case ChannelTypes.ORDER_BOOK | ChannelTypes.DETAIL_ORDER_BOOK | ChannelTypes.DIFF_ORDER_BOOK:
                e = "data"
                BasicAssertions.check_equal(p, e)
            case ChannelTypes.LIVE_TRADES:
                e = "trade"
                BasicAssertions.check_equal(p, e)
            case ChannelTypes.LIVE_ORDERS:
                e = "order"
                BasicAssertions.check_sub_in_full(p, e)
            case ChannelTypes.FUNDING_RATE:
                e = "funding_rate"
                BasicAssertions.check_sub_in_full(p, e)
            case _:
                pass
