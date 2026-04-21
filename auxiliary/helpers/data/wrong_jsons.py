from auxiliary.helpers.data.markets import MARKETS
from auxiliary.helpers.help_functions.modify_elements_functions import ModifyElements

INVALID_JSONS = [
    '{"event": "$EVENT", "data": {"channel": "$CHANNEL",}}',
    "{'event': '$EVENT', 'data': {'channel': '$CHANNEL'}}",
    '{"event": "$EVENT", "data": [{"channel": "$CHANNEL"}]}',
    '{"event": "$EVENT" "data": {"channel": "$CHANNEL"}}',
    '{event: "$EVENT", "data": {"channel": "$CHANNEL"}}',
    '{"event": "$EVENT", "data": {"channel": "$CHANNEL"}',
    '{"event": "$EVENT", "data": {"channel": "$CHANNEL"}}}',
    '{"event" "$EVENT", "data": {"channel": "$CHANNEL"}}',
    '{"event": "$EVENT", "data": {"channel": $CHANNEL}}',
    '{"event": , "data": {"channel": $CHANNEL}}',
    '{"event": 1, "data": {"channel": $CHANNEL}}',
    '{"event": "$EVENT", null: {"channel": "$CHANNEL"}}',
    '{null: "$EVENT", "data": {"channel": "$CHANNEL"}}',
    '{"event": "$EVENT", "data": {null: "$CHANNEL"}}',
    '{"event": "$EVENT", 1: {"channel": "$CHANNEL"}}',
    '{1: "$EVENT", "data": {"channel": "$CHANNEL"}}',
    '{"event": "$EVENT", "data": {1: "$CHANNEL"}}',
    '{"event": "$EVENT", : {"channel": "$CHANNEL"}}',
    '{: "$EVENT", "data": {"channel": "$CHANNEL"}}',
    '{"event": "$EVENT", "data": {: "$CHANNEL"}}',
]

BAD_SUBSCRIPTION = [
    '{"event": "$EVENT", "dat": {"channel": "$CHANNEL_TYPE_aaveeur"}}',
    '{"event": "$EVENT", "data": {"channe": "$CHANNEL_TYPE_aaveeur"}}',
    '{"event": "$EVENT", "data": {"": "$CHANNEL_TYPE_aaveeur"}}',
    '{"event": "$EVENT", "": {"channel": "$CHANNEL_TYPE_aaveeur"}}',
    '{"event": "$EVENT", "data": {"channel": null}}',
    '{"event": "$EVENT", "data": {"channel": 1}}',
]

INVALID_CHANNEL_OB = [
    '{"event": "$EVENT", "data": {"channel": ""}}',
    '{"event": "$EVENT", "data": {"channel": "order"}}',
    '{"event": "$EVENT", "data": {"channel": "order_"}}',
    '{"event": "$EVENT", "data": {"channel": "order_boo"}}'
]

INVALID_CHANNEL_LT = [
    '{"event": "$EVENT", "data": {"channel": ""}}',
    '{"event": "$EVENT", "data": {"channel": "live"}}',
    '{"event": "$EVENT", "data": {"channel": "live_"}}',
    '{"event": "$EVENT", "data": {"channel": "live_trade"}}'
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
    '{"event": "$EVENT", "data": {"channel": "$CHANNEL_TYPE"}}',
    '{"event": "$EVENT", "data": {"channel": "$CHANNEL_TYPE_"}}',
    '{"event": "$EVENT", "data": {"channel": "$CHANNEL_TYPE_b"}}',
    '{"event": "$EVENT", "data": {"channel": "$CHANNEL_TYPE_' + ModifyElements.get_str_without_first(one_channel) + '"}}',
    '{"event": "$EVENT", "data": {"channel": "$CHANNEL_TYPE_' + ModifyElements.get_str_without_last(one_channel) + '"}}',
    '{"event": "$EVENT", "data": {"channel": "$CHANNEL_TYPE_' + ModifyElements.modify_random_char(one_channel) + '"}}'
]

WRONG_DATA_EVENTS = [
    '{"event": "bts:$UNsubscrib", "data": {"channel": "$CHANNEL_TYPE_aaveeur"}}',
    '{"event": "ts:$UNsubscribe", "data": {"channel": "$CHANNEL_TYPE_aaveeur"}}'
]

WRONG_EVENTS = [
    '{"even": "$EVENT", "data": {"channel": "$CHANNEL_TYPE_aaveeur"}}',
    '{"vent": "$EVENT", "data": {"channel": "$CHANNEL_TYPE_aaveeur"}}',
    '{"": "$EVENT", "data": {"channel": "$CHANNEL_TYPE_aaveeur"}}',
    '{"event": "", "data": {"channel": "$CHANNEL_TYPE_aaveeur"}}',
    '{"event": null, "data": {"channel": "$CHANNEL_TYPE_aaveeur"}}'
]
