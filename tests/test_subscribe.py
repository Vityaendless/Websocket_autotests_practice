import json
import pytest
import asyncio

from auxiliary.helpers.schemas import Schema
from auxiliary.helpers.assertions import BasicAssertions


class TestSubscribe:

    @pytest.mark.asyncio
    async def test_success_subscribe_order_book(self, automator, get_ws_url, get_schemas):
        channel = "order_book_taousd-perp"
        # channel = "order_book_btcusd"
        await automator.ws.connect(get_ws_url)
        print("STATE:", automator.ws.conn.state)
        assert automator.ws.conn.state.name == "OPEN"
        await automator.ws.send(json.dumps({
            "event": "bts:subscribe",
            "data": {
                "channel": channel
            }
        }))
        try:
            msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
        except asyncio.TimeoutError:
            assert False, "Don't get success subscription message for 5 seconds"
        print("CHECK DATA: " + msg)
        Schema.validate_schema(msg, get_schemas["subscribe_success_schema"])
        BasicAssertions.check_equal(json.loads(msg)["channel"], channel)
        await automator.ws.close()
        assert automator.ws.conn.state.name == "CLOSED"

    # @pytest.mark.asyncio
    # async def test_check_success_order_book_data(self, automator, get_ws_url, get_schemas):
    #     channel = "order_book_zrxusd"
    #     # channel = "order_book_btcusd"
    #     # channel = "live_trades_btcusd"
    #     await automator.ws.connect(get_ws_url)
    #     print("STATE:", automator.ws.conn.state)
    #     assert automator.ws.conn.state.name == "OPEN"
    #     # await automator.ws.send(json.dumps({
    #     #     "event": "bts:subscribe",
    #     #     "data": {
    #     #         "channel": channel
    #     #     }
    #     # }))
    #     messages = []
    #     print("SEND")
    #     for _ in range(5):
    #         try:
    #             msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
    #             messages.append(msg)
    #             print(msg)
    #         except asyncio.TimeoutError:
    #             print("There's only subscription, without any data")
    #             break
    #     print("CHECK DATA")
    #     Schema.validate_schema(messages[0], get_schemas["subscribe_success_schema"])
    #     BasicAssertions.check_equal(json.loads(messages[0])["channel"], channel)
    #     for message in messages[1:]:
    #         Schema.validate_schema(message, get_schemas["subscribe_data_schema"])
    #         BasicAssertions.check_equal(json.loads(message)["channel"], channel)
    #     await automator.ws.close()
    #     assert automator.ws.conn.state.name == "CLOSED"
