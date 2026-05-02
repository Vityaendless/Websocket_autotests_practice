from auxiliary.helpers.data.markets import MARKETS
from auxiliary.helpers.constants.channel_info import EventName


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
    '',
    '""'
]

INVALID_HB_JSONS = [
    '{"event": "bts:heartbeat"',
    '"event": "bts:heartbeat"}',
    '{"event": "bts:heartbeat"}}',
    '{{"event": "bts:heartbeat"}',
    '{event": "bts:heartbeat"}',
    '{"event: "bts:heartbeat"}',
    '{event: "bts:heartbeat"}',
    '{"event" "bts:heartbeat"}',
    '{"event": bts:heartbeat"}',
    '{"event": "bts:heartbeat}',
    '{"event": bts:heartbeat}',
    '{"event": 0}',
    '{"event": }',
    '{: "bts:heartbeat"}',
    '{0: "bts:heartbeat"}',
    '{null: "bts:heartbeat}"',
    '',
    '""'
]

BAD_SUBSCRIPTION = [
    '{"event": "$EVENT", "dat": {"channel": "$CHANNEL"}}',
    '{"event": "$EVENT", "data": {"channe": "$CHANNEL"}}',
    '{"event": "$EVENT", "data": {"": "$CHANNEL"}}',
    '{"event": "$EVENT", "": {"channel": "$CHANNEL"}}',
    '{"event": "$EVENT", "data": {"channel": null}}',
    '{"event": "$EVENT", "data": {"channel": 1}}',
    '{}'
]

BAD_SUBSCRIPTION_HB = [
    '{"event": "bts:heartbea"}',
    '{"event": "ts:heartbeat"}',
    '{"vent": "bts:heartbeat"}',
    '{"even": "bts:heartbeat"}',
    '{"": "bts:heartbeat"}',
    '{"event": ""}',
    '{"event": null}',
    '{}'
]

INVALID_CHANNEL = [
    '{"event": "$EVENT", "data": {"channel": "order"}}',
    '{"event": "$EVENT", "data": {"channel": "order_"}}',
    '{"event": "$EVENT", "data": {"channel": "order_boo"}}',
    '{"event": "$EVENT", "data": {"channel": "live"}}',
    '{"event": "$EVENT", "data": {"channel": "live_"}}',
    '{"event": "$EVENT", "data": {"channel": "live_trade"}}',
    '{"event": "$EVENT", "data": {"channel": "live_order"}}',
    '{"event": "$EVENT", "data": {"channel": "detail"}}',
    '{"event": "$EVENT", "data": {"channel": "detail_"}}',
    '{"event": "$EVENT", "data": {"channel": "detail_order"}}',
    '{"event": "$EVENT", "data": {"channel": "detail_order_"}}',
    '{"event": "$EVENT", "data": {"channel": "detail_order_boo"}}',
    '{"event": "$EVENT", "data": {"channel": "diff"}}',
    '{"event": "$EVENT", "data": {"channel": "diff_"}}',
    '{"event": "$EVENT", "data": {"channel": "diff_order"}}',
    '{"event": "$EVENT", "data": {"channel": "diff_order_"}}',
    '{"event": "$EVENT", "data": {"channel": "diff_order_boo"}}',
    '{"event": "$EVENT", "data": {"channel": "funding"}}',
    '{"event": "$EVENT", "data": {"channel": "funding_"}}',
    '{"event": "$EVENT", "data": {"channel": "funding_rat"}}'
]

from auxiliary.helpers.help_functions.modify_elements_functions import ModifyElements

ERROR_MSGS = {
    "invalid_json": lambda event, channel:
    ModifyElements.get_random_elements(INVALID_JSONS).replace("$EVENT", event).replace("$CHANNEL", channel),
    "bad_subscription": lambda event, channel:
    ModifyElements.get_random_elements(BAD_SUBSCRIPTION).replace("$EVENT", event).replace("$CHANNEL", channel),
    "invalid_channel": lambda event, channel:
    ModifyElements.get_random_elements(INVALID_CHANNEL).replace("$EVENT", event)
}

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
    '{"event": "bts:$UNsubscrib", "data": {"channel": "$CHANNEL"}}',
    '{"event": "ts:$UNsubscribe", "data": {"channel": "$CHANNEL"}}'
]

WRONG_EVENTS = [
    '{"even": "$EVENT", "data": {"channel": "$CHANNEL"}}',
    '{"vent": "$EVENT", "data": {"channel": "$CHANNEL"}}',
    '{"": "$EVENT", "data": {"channel": "$CHANNEL"}}',
    '{"event": "", "data": {"channel": "$CHANNEL"}}',
    '{"event": null, "data": {"channel": "$CHANNEL"}}'
]

ERROR_DATA = {
    "wrong_event": lambda event, channel, channel_type:
    ModifyElements.get_random_elements(WRONG_EVENTS).replace("$EVENT", event).replace("$CHANNEL", channel),
    "wrong_channel": lambda event, channel, channel_type:
    ModifyElements.get_random_elements(WRONG_CHANNELS).replace("$EVENT", event).replace("$CHANNEL_TYPE", channel_type),
    "wrong_data_event": lambda event, channel, channel_type:
    ModifyElements.get_random_elements(WRONG_DATA_EVENTS).replace("$UN", "un" if event == EventName.UNSUBSCRIBE else "")
    .replace("$CHANNEL", channel),
}
