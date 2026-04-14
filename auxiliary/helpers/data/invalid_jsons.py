INVALID_JSONS = [
    '{"event": "bts:subscribe", "data": {"channel": "$CHANNEL",}}',
    "{'event': 'bts:subscribe', 'data': {'channel': '$CHANNEL'}}",
    '{"event": "bts:subscribe", "data": [{"channel": "$CHANNEL"}]}',
    '{"event": "bts:subscribe" "data": {"channel": "$CHANNEL"}}',
    '{event: "bts:subscribe", "data": {"channel": "$CHANNEL"}}',
    '{"event": "bts:subscribe", "data": {"channel": "$CHANNEL"}',
    '{"event": "bts:subscribe", "data": {"channel": "$CHANNEL"}}}'
]
