import json
import pytest
import asyncio

from auxiliary.helpers.schemas import Schema
from auxiliary.helpers.assertions import BasicAssertions
from auxiliary.helpers.constants.channel_info import ChannelTypes, EventStatus, EventName
from auxiliary.helpers.constants.connection_info import Connection
from auxiliary.helpers.data.markets import MARKETS


class TestSubscribeOrderBook:

    @pytest.mark.asyncio
    async def test_success_subscribe_order_book(self, automator, get_ws_url, get_schemas, market):
        channel = ChannelTypes.ORDER_BOOK + market
        await automator.ws.connect(get_ws_url)
        try:
            BasicAssertions.check_equal(automator.ws.conn.state.name, Connection.OPEN)
            await automator.ws.send(json.dumps({
                "event": EventName.SUBSCRIBE,
                "data": {
                    "channel": channel
                }
            }))
            msg = await automator.ws.wait_for_data()
            Schema.validate_schema(msg, get_schemas["subscribe_success_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.SUCCESS_SUBSCRIPTION)
            BasicAssertions.check_equal(data["channel"], channel)
        finally:
            await automator.ws.close()
            BasicAssertions.check_equal(automator.ws.conn.state.name, Connection.CLOSED)

    @pytest.mark.asyncio
    async def test_check_success_order_book_data(self, automator, get_ws_url, get_schemas, market):
        channel = ChannelTypes.ORDER_BOOK + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(json.dumps({
                "event": EventName.SUBSCRIBE,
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
            assert len(messages) > 1, f'No data: {messages}'
            for message in messages[1:]:
                Schema.validate_schema(message, get_schemas["subscribe_order_book_data_schema"])
                data = json.loads(message)
                BasicAssertions.check_equal(data["channel"], channel)
                BasicAssertions.check_equal(data["event"], "data")
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_invalid_json_order_book(self, automator, get_ws_url, get_schemas, invalid_json):
        channel = ChannelTypes.ORDER_BOOK + MARKETS[0]
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(invalid_json.replace("$CHANNEL", channel))
            msg = await automator.ws.wait_for_data()
            Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
            BasicAssertions.check_equal(data["data"]["message"], "Incorrect JSON format.")
            BasicAssertions.check_not_equal(data["channel"], channel)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_bad_subscription_order_book(self, automator, get_ws_url, get_schemas, bad_subscription):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(bad_subscription)
            msg = await automator.ws.wait_for_data()
            Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
            BasicAssertions.check_equal(data["data"]["message"], "Bad subscription string.")
            BasicAssertions.check_equal(data["channel"], "")
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_invalid_channel_order_book(self, automator, get_ws_url, get_schemas, invalid_channel):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(invalid_channel)
            msg = await automator.ws.wait_for_data()
            Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
            BasicAssertions.check_equal(data["data"]["message"], "Invalid channel provided.")
            BasicAssertions.check_equal(data["channel"], "")
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_incorrect_channel_order_book(self, automator, get_ws_url, get_schemas, wrong_channel):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send('{"event": "bts:subscribe", "data": {"channel": "' + wrong_channel + '"}}')
            messages = []
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    messages.append(msg)
                except asyncio.TimeoutError:
                    print("There's only subscription, without any data")
                    break
            assert len(messages) == 1, f'Data in incorrect channel: {messages}'
            Schema.validate_schema(messages[0], get_schemas["subscribe_success_schema"])
            data = json.loads(messages[0])
            BasicAssertions.check_equal(data["event"], EventStatus.SUCCESS_SUBSCRIPTION)
            BasicAssertions.check_equal(data["channel"], wrong_channel)
        finally:
            await automator.ws.close()


class TestSubscribeLiveTrades:
    @pytest.mark.asyncio
    async def test_success_subscribe_live_trades(self, automator, get_ws_url, get_schemas, market):
        channel = ChannelTypes.LIVE_TRADES + market
        await automator.ws.connect(get_ws_url)
        try:
            BasicAssertions.check_equal(automator.ws.conn.state.name, Connection.OPEN)
            await automator.ws.send(json.dumps({
                "event": EventName.SUBSCRIBE,
                "data": {
                    "channel": channel
                }
            }))
            msg = await automator.ws.wait_for_data()
            Schema.validate_schema(msg, get_schemas["subscribe_success_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.SUCCESS_SUBSCRIPTION)
            BasicAssertions.check_equal(data["channel"], channel)
        finally:
            await automator.ws.close()
            BasicAssertions.check_equal(automator.ws.conn.state.name, Connection.CLOSED)

    @pytest.mark.asyncio
    async def test_check_success_live_trades_data(self, automator, get_ws_url, get_schemas, market):
        channel = ChannelTypes.LIVE_TRADES + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(json.dumps({
                "event": EventName.SUBSCRIBE,
                "data": {
                    "channel": channel
                }
            }))
            messages = []
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=20)
                    messages.append(msg)
                except asyncio.TimeoutError:
                    print("There's only subscription, without any data")
                    break
            assert len(messages) > 1, f'No data: {messages}'
            for message in messages[1:]:
                Schema.validate_schema(message, get_schemas["subscribe_live_trades_data_schema"])
                data = json.loads(message)
                BasicAssertions.check_equal(data["channel"], channel)
                BasicAssertions.check_equal(data["event"], "trade")
        finally:
            await automator.ws.close()
