import json
import pytest

from auxiliary.helpers.schemas import Schema
from auxiliary.helpers.assertions import BasicAssertions


class TestSubscribe:

    @pytest.mark.asyncio
    async def test_success_subscribe(self, automator, get_ws_url, get_schemas):
        channel = "order_book_btcusd"
        await automator.ws.connect(get_ws_url)
        print("STATE:", automator.ws.conn.state)
        assert automator.ws.conn.state.name == "OPEN"
        await automator.ws.send(json.dumps({
            "event": "bts:subscribe",
            "data": {
                "channel": channel
            }
        }))
        messages = []
        print("SEND")
        for _ in range(10):
            msg = await automator.ws.recv()
            messages.append(msg)
            print(msg)
        print("CHECK DATA")
        Schema.validate_schema(messages[0], get_schemas["subscribe_success_schema"])
        BasicAssertions.check_equal(json.loads(messages[0])["channel"], channel)
        for message in messages[1:]:
            Schema.validate_schema(message, get_schemas["subscribe_data_schema"])
            BasicAssertions.check_equal(json.loads(message)["channel"], channel)
        await automator.ws.close()
        assert automator.ws.conn.state.name == "CLOSED"
