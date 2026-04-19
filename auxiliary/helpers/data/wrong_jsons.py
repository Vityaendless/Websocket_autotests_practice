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
    '{"event": "bts:subscribe", "data": {"channel": $CHANNEL}}',
]

BAD_SUBSCRIPTION = [
    '{"event": "bts:subscribe", "dat": {"channel": "$CHANNEL_TYPE_aaveeur"}}',
    '{"event": "bts:subscribe", "data": {"channe": "$CHANNEL_TYPE_aaveeur"}}',
    '{"event": "bts:subscribe", "data": {"channel": null}}',
    '{"event": "bts:subscribe", "data": {"channel": 1}}',
]

INVALID_CHANNEL_OB = [
    '{"event": "bts:subscribe", "data": {"channel": ""}}',
    '{"event": "bts:subscribe", "data": {"channel": "order"}}',
    '{"event": "bts:subscribe", "data": {"channel": "order_"}}',
    '{"event": "bts:subscribe", "data": {"channel": "order_boo"}}'
]

INVALID_CHANNEL_LT = [
    '{"event": "bts:subscribe", "data": {"channel": ""}}',
    '{"event": "bts:subscribe", "data": {"channel": "live"}}',
    '{"event": "bts:subscribe", "data": {"channel": "live_"}}',
    '{"event": "bts:subscribe", "data": {"channel": "live_trade"}}'
]

INVALID_CHANNEL_LO = [
    '{"event": "bts:subscribe", "data": {"channel": ""}}',
    '{"event": "bts:subscribe", "data": {"channel": "live"}}',
    '{"event": "bts:subscribe", "data": {"channel": "live_"}}',
    '{"event": "bts:subscribe", "data": {"channel": "live_order"}}'
]

INVALID_CHANNEL_DOB = [
    '{"event": "bts:subscribe", "data": {"channel": ""}}',
    '{"event": "bts:subscribe", "data": {"channel": "detail"}}',
    '{"event": "bts:subscribe", "data": {"channel": "detail_"}}',
    '{"event": "bts:subscribe", "data": {"channel": "detail_order"}}',
    '{"event": "bts:subscribe", "data": {"channel": "detail_order_"}}',
    '{"event": "bts:subscribe", "data": {"channel": "detail_order_boo"}}',
]

INVALID_CHANNEL_DiffOB = [
    '{"event": "bts:subscribe", "data": {"channel": ""}}',
    '{"event": "bts:subscribe", "data": {"channel": "diff"}}',
    '{"event": "bts:subscribe", "data": {"channel": "diff_"}}',
    '{"event": "bts:subscribe", "data": {"channel": "diff_order"}}',
    '{"event": "bts:subscribe", "data": {"channel": "diff_order_"}}',
    '{"event": "bts:subscribe", "data": {"channel": "diff_order_boo"}}',
]

INVALID_CHANNEL_FR = [
    '{"event": "bts:subscribe", "data": {"channel": ""}}',
    '{"event": "bts:subscribe", "data": {"channel": "funding"}}',
    '{"event": "bts:subscribe", "data": {"channel": "funding_"}}',
    '{"event": "bts:subscribe", "data": {"channel": "funding_rat"}}'
]

one_channel = ModifyElements.get_random_elements(MARKETS)

WRONG_CHANNELS = [
    "$CHANNEL_TYPE",
    "$CHANNEL_TYPE_",
    "$CHANNEL_TYPE_b",
    "$CHANNEL_TYPE_" + ModifyElements.get_str_without_first(one_channel),
    "$CHANNEL_TYPE_" + ModifyElements.get_str_without_last(one_channel),
    "$CHANNEL_TYPE_" + ModifyElements.modify_random_char(one_channel)
]
