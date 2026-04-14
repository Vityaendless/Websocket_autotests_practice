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
    '{"event": "bts:subscribe", "data": {"channel": ""}}'
]
