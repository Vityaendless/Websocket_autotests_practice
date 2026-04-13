import json
import pytest
import asyncio

from auxiliary.helpers.schemas import Schema
from auxiliary.helpers.assertions import BasicAssertions
from auxiliary.helpers.constants.channel_types import ChannelTypes


class TestSubscribe:

    @pytest.mark.asyncio
    async def test_success_subscribe_order_book(self, automator, get_ws_url, get_schemas, market):
        channel = ChannelTypes.ORDER_BOOK + market
        await automator.ws.connect(get_ws_url)
        BasicAssertions.check_equal(automator.ws.conn.state.name, "OPEN")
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
        Schema.validate_schema(msg, get_schemas["subscribe_success_schema"])
        BasicAssertions.check_equal(json.loads(msg)["channel"], channel)
        await automator.ws.close()
        BasicAssertions.check_equal(automator.ws.conn.state.name, "CLOSED")

    @pytest.mark.asyncio
    async def test_check_success_order_book_data(self, automator, get_ws_url, get_schemas, market):
        channel = ChannelTypes.ORDER_BOOK + market
        await automator.ws.connect(get_ws_url)
        await automator.ws.send(json.dumps({
            "event": "bts:subscribe",
            "data": {
                "channel": channel
            }
        }))
        messages = []
        for _ in range(5):
            try:
                msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                messages.append(msg)
            except asyncio.TimeoutError:
                print("There's only subscription, without any data")
                break
        if len(messages) > 1:
            for message in messages[1:]:
                Schema.validate_schema(message, get_schemas["subscribe_data_schema"])
                BasicAssertions.check_equal(json.loads(message)["channel"], channel)
        else:
            assert False, f'No data: {messages}'
        await automator.ws.close()
