import asyncio
import json
import pytest


class TestSubscribe:

    @pytest.mark.asyncio
    async def test_success_subscribe(self, automator, get_ws_url):
        await automator.ws.connect(get_ws_url)
        print("STATE:", automator.ws.conn.state)
        await automator.ws.send(json.dumps({
            "event": "bts:subscribe",
            "data": {
                "channel": "order_book_btcusd"
            }
        }))
        print("SEND")
        msg = await automator.ws.recv()
        print("MSG:", repr(msg))
        assert "subscription_succeeded" in msg
