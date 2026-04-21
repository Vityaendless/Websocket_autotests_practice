import json
import pytest
import asyncio

from auxiliary.helpers.schemas import Schema
from auxiliary.helpers.assertions import BasicAssertions
from auxiliary.helpers.constants.channel_info import ChannelTypes, EventStatus, EventName, DataMessage
from auxiliary.helpers.constants.connection_info import Connection
from auxiliary.helpers.data.markets import MARKETS


class TestUnsubscribeOrderBook:

    @pytest.mark.asyncio
    async def test_success_unsubscribe_order_book(self, automator, get_ws_url, get_schemas, market):
        channel = ChannelTypes.ORDER_BOOK + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            BasicAssertions.check_equal(automator.ws.conn.state.name, Connection.OPEN)
            await automator.ws.send(json.dumps({
                "event": EventName.UNSUBSCRIBE,
                "data": {
                    "channel": channel
                }
            }))
            msg = await automator.ws.wait_for_data()
            Schema.validate_schema(msg, get_schemas["subscribe_success_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.SUCCESS_UNSUBSCRIPTION)
            BasicAssertions.check_equal(data["channel"], channel)
        finally:
            await automator.ws.close()
            BasicAssertions.check_equal(automator.ws.conn.state.name, Connection.CLOSED)

    @pytest.mark.asyncio
    async def test_unsubscribe_invalid_json_order_book(self, automator, get_ws_url, get_schemas, invalid_json):
        channel = ChannelTypes.ORDER_BOOK + "_" + MARKETS[0]
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(invalid_json.replace("$EVENT", EventName.UNSUBSCRIBE).replace("$CHANNEL", channel))
            msg = await automator.ws.wait_for_data()
            Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
            BasicAssertions.check_equal(data["data"]["message"], DataMessage.INCORRECT_JSON)
            BasicAssertions.check_not_equal(data["channel"], channel)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_unsubscribe_bad_subscription_order_book(self, automator, get_ws_url, get_schemas, bad_subscription):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(
                bad_subscription
                .replace("$EVENT", EventName.UNSUBSCRIBE)
                .replace("$CHANNEL_TYPE", ChannelTypes.ORDER_BOOK)
            )
            msg = await automator.ws.wait_for_data()
            Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
            BasicAssertions.check_equal(data["data"]["message"], DataMessage.BAD_SUBSCRIPTION)
            BasicAssertions.check_equal(data["channel"], "")
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_unsubscribe_invalid_channel_order_book(
            self, automator, get_ws_url, get_schemas, invalid_channel_order_book
    ):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(invalid_channel_order_book.replace("$EVENT", EventName.UNSUBSCRIBE))
            msg = await automator.ws.wait_for_data()
            Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
            BasicAssertions.check_equal(data["data"]["message"], DataMessage.INVALID_CHANNEL)
            BasicAssertions.check_equal(data["channel"], "")
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_unsubscribe_incorrect_channel_order_book(self, automator, get_ws_url, get_schemas, wrong_channel):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(
                wrong_channel
                .replace("$EVENT", EventName.UNSUBSCRIBE)
                .replace("$CHANNEL_TYPE", ChannelTypes.ORDER_BOOK)
            )
            messages = []
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    messages.append(msg)
                except asyncio.TimeoutError:
                    print("There's only unsubscription, without any data")
                    break
            assert len(messages) == 1, f'Data in incorrect channel: {messages}'
            Schema.validate_schema(messages[0], get_schemas["subscribe_success_schema"])
            data = json.loads(messages[0])
            BasicAssertions.check_equal(data["event"], EventStatus.SUCCESS_UNSUBSCRIPTION)
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.ORDER_BOOK)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_unsubscribe_incorrect_event_order_book(self, automator, get_ws_url, get_schemas, wrong_event):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_event
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", ChannelTypes.ORDER_BOOK))
            messages = []
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    messages.append(msg)
                except asyncio.TimeoutError:
                    print("There's only unsubscription, without any data")
                    break
            assert len(messages) == 1, f'Data in incorrect event: {messages}'
            Schema.validate_schema(messages[0], get_schemas["subscribe_success_schema"])
            data = json.loads(messages[0])
            BasicAssertions.check_equal(data["event"], "")
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.ORDER_BOOK)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_unsubscribe_incorrect_event_data_order_book(
            self, automator, get_ws_url, get_schemas, wrong_data_event
    ):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_data_event
                                    .replace("$UN", "un")
                                    .replace("$CHANNEL_TYPE", ChannelTypes.ORDER_BOOK))
            messages = []
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    messages.append(msg)
                except asyncio.TimeoutError:
                    print("There's only unsubscription, without any data")
                    break
            assert len(messages) == 1, f'Data in incorrect event: {messages}'
            Schema.validate_schema(messages[0], get_schemas["subscribe_success_schema"])
            data = json.loads(messages[0])
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.ORDER_BOOK)
        finally:
            await automator.ws.close()


class TestUnsubscribeLiveTrades:
    @pytest.mark.asyncio
    async def test_success_unsubscribe_live_trades(self, automator, get_ws_url, get_schemas, market):
        channel = ChannelTypes.LIVE_TRADES + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            BasicAssertions.check_equal(automator.ws.conn.state.name, Connection.OPEN)
            await automator.ws.send(json.dumps({
                "event": EventName.UNSUBSCRIBE,
                "data": {
                    "channel": channel
                }
            }))
            msg = await automator.ws.wait_for_data()
            Schema.validate_schema(msg, get_schemas["subscribe_success_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.SUCCESS_UNSUBSCRIPTION)
            BasicAssertions.check_equal(data["channel"], channel)
        finally:
            await automator.ws.close()
            BasicAssertions.check_equal(automator.ws.conn.state.name, Connection.CLOSED)

    @pytest.mark.asyncio
    async def test_unsubscribe_invalid_json_live_trades(self, automator, get_ws_url, get_schemas, invalid_json):
        channel = ChannelTypes.LIVE_TRADES + "_" + MARKETS[0]
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(invalid_json.replace("$EVENT", EventName.UNSUBSCRIBE).replace("$CHANNEL", channel))
            msg = await automator.ws.wait_for_data()
            Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
            BasicAssertions.check_equal(data["data"]["message"], DataMessage.INCORRECT_JSON)
            BasicAssertions.check_not_equal(data["channel"], channel)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_unsubscribe_bad_subscription_live_trades(self, automator, get_ws_url, get_schemas, bad_subscription):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(
                bad_subscription
                .replace("$EVENT", EventName.UNSUBSCRIBE)
                .replace("$CHANNEL_TYPE", ChannelTypes.LIVE_TRADES)
            )
            msg = await automator.ws.wait_for_data()
            Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
            BasicAssertions.check_equal(data["data"]["message"], DataMessage.BAD_SUBSCRIPTION)
            BasicAssertions.check_equal(data["channel"], "")
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_unsubscribe_invalid_channel_live_trades(
            self, automator, get_ws_url, get_schemas, invalid_channel_live_trades
    ):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(invalid_channel_live_trades.replace("$EVENT", EventName.UNSUBSCRIBE))
            msg = await automator.ws.wait_for_data()
            Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
            BasicAssertions.check_equal(data["data"]["message"], DataMessage.INVALID_CHANNEL)
            BasicAssertions.check_equal(data["channel"], "")
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_unsubscribe_incorrect_channel_live_trades(self, automator, get_ws_url, get_schemas, wrong_channel):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_channel
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", ChannelTypes.LIVE_TRADES))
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
            BasicAssertions.check_equal(data["event"], EventStatus.SUCCESS_UNSUBSCRIPTION)
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.LIVE_TRADES)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_unsubscribe_incorrect_event_live_trades(self, automator, get_ws_url, get_schemas, wrong_event):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_event
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", ChannelTypes.LIVE_TRADES))
            messages = []
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    messages.append(msg)
                except asyncio.TimeoutError:
                    print("There's only subscription, without any data")
                    break
            assert len(messages) == 1, f'Data in incorrect event: {messages}'
            Schema.validate_schema(messages[0], get_schemas["subscribe_success_schema"])
            data = json.loads(messages[0])
            BasicAssertions.check_equal(data["event"], "")
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.LIVE_TRADES)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_unsubscribe_incorrect_event_data_live_trades(
            self, automator, get_ws_url, get_schemas, wrong_data_event
    ):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_data_event
                                    .replace("$UN", "un")
                                    .replace("$CHANNEL_TYPE", ChannelTypes.LIVE_TRADES))
            messages = []
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    messages.append(msg)
                except asyncio.TimeoutError:
                    print("There's only subscription, without any data")
                    break
            assert len(messages) == 1, f'Data in incorrect event: {messages}'
            Schema.validate_schema(messages[0], get_schemas["subscribe_success_schema"])
            data = json.loads(messages[0])
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.LIVE_TRADES)
        finally:
            await automator.ws.close()
