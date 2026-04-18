from auxiliary.helpers.data.markets import MARKETS
from auxiliary.helpers.help_functions.modify_elements_functions import ModifyElements

INVALID_JSONS = [
    '{"event": "bts:subscribe", "data": {"channel": "$CHANNEL",}}',
    "{'event': 'bts:subscribe', 'data': {'channel': '$CHANNEL'}}",
    '{"event": "bts:subscribe", "data": [{"channel": "$CHANNEL"}]}',
    '{"event": "bts:subscribe" "data": {"channel": "$CHANNEL"}}',
    '{event: "bts:subscribe", "data": {"channel": "$CHANNEL"}}',
    '{"event": "bts:subscribe", "data": {"channel": "$CHANNEL"}',
    '{"event": "bts:subscribe", "data": {"channel": "$CHANNEL"}}}',
    '{"event" "bts:subscribe", "data": {"channel": "$CHANNEL"}}}',
    '{"event": "bts:subscribe", "data": {"channel": order_book_aaveeur}}',
]

BAD_SUBSCRIPTION = [
    '{"event": "bts:subscribe", "dat": {"channel": "order_book_aaveeur"}}',
    '{"event": "bts:subscribe", "data": {"channe": "order_book_aaveeur"}}',
    '{"event": "bts:subscribe", "data": {"channel": null}}',
    '{"event": "bts:subscribe", "data": {"channel": 1}}',
]

INVALID_CHANNEL = [
    '{"event": "bts:subscribe", "data": {"channel": ""}}',
    '{"event": "bts:subscribe", "data": {"channel": "order"}}',
    '{"event": "bts:subscribe", "data": {"channel": "order_"}}',
    '{"event": "bts:subscribe", "data": {"channel": "order_boo"}}'
]

one_channel = ModifyElements.get_random_elements(MARKETS)

WRONG_CHANNELS = [
    "order_book",
    "order_book_",
    "order_book_b",
    "order_book_" + ModifyElements.get_str_without_first(one_channel),
    "order_book_" + ModifyElements.get_str_without_last(one_channel),
    "order_book_" + ModifyElements.modify_random_char(one_channel)
]
