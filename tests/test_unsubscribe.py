import json
import pytest
import asyncio

from auxiliary.helpers.schemas import Schema
from auxiliary.helpers.assertions import BasicAssertions
from auxiliary.helpers.constants.channel_info import ChannelTypes, EventStatus, EventName, DataMessage
from auxiliary.helpers.constants.connection_info import Connection
from auxiliary.helpers.data.markets import MARKETS
from auxiliary.helpers.help_functions import ModifyElements


class TestUnsubscribeOrderBook:
    @pytest.mark.asyncio
    async def test_success_unsubscribe(self, automator, get_ws_url, get_schemas, channel_type, market):
        channel = ModifyElements.create_channel(channel_type, market)
        await automator.ws.connect(get_ws_url)
        try:
            BasicAssertions.check_equal(automator.ws.conn.state.name, Connection.OPEN)
            await automator.ws.send(json.dumps({"event": EventName.UNSUBSCRIBE, "data": {"channel": channel}}))
            msgs = await automator.ws.wait_for_data()
            msg = msgs[0]
            Schema.validate_schema(msg, get_schemas["subscribe_success_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.SUCCESS_UNSUBSCRIPTION)
            BasicAssertions.check_equal(data["channel"], channel)
        finally:
            await automator.ws.close()
            BasicAssertions.check_equal(automator.ws.conn.state.name, Connection.CLOSED)

    @pytest.mark.asyncio
    async def test_unsubscribe_invalid_json(self, ws_connection, get_schemas, channel_type, invalid_json):
        random_market = ModifyElements.get_random_elements(MARKETS)
        channel = ModifyElements.create_channel(channel_type, random_market)
        await ws_connection.send(invalid_json.replace("$EVENT", EventName.UNSUBSCRIBE).replace("$CHANNEL", channel))
        msgs = await ws_connection.wait_for_data()
        BasicAssertions.check_equal(len(msgs), 1)
        msg = msgs[0]
        Schema.validate_schema(msg, scheme=get_schemas["wrong_json_schema"])
        data = json.loads(msg)
        BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
        BasicAssertions.check_equal(data["data"]["message"], DataMessage.INCORRECT_JSON)
        BasicAssertions.check_not_equal(data["channel"], channel)

    @pytest.mark.asyncio
    async def test_unsubscribe_bad_subscription(self, ws_connection, get_schemas, channel_type, bad_subscription):
        random_market = ModifyElements.get_random_elements(MARKETS)
        channel = ModifyElements.create_channel(channel_type, random_market)
        await ws_connection.send(bad_subscription.replace("$EVENT", EventName.UNSUBSCRIBE).replace("$CHANNEL", channel))
        msgs = await ws_connection.wait_for_data()
        BasicAssertions.check_equal(len(msgs), 1)
        msg = msgs[0]
        Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
        data = json.loads(msg)
        BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
        BasicAssertions.check_equal(data["data"]["message"], DataMessage.BAD_SUBSCRIPTION)
        BasicAssertions.check_equal(data["channel"], "")

    @pytest.mark.asyncio
    async def test_unsubscribe_invalid_channel(self, ws_connection, get_schemas, invalid_channel):
        await ws_connection.send(invalid_channel.replace("$EVENT", EventName.UNSUBSCRIBE))
        msgs = await ws_connection.wait_for_data()
        BasicAssertions.check_equal(len(msgs), 1)
        msg = msgs[0]
        Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
        data = json.loads(msg)
        BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
        BasicAssertions.check_equal(data["data"]["message"], DataMessage.INVALID_CHANNEL)
        BasicAssertions.check_equal(data["channel"], "")

    @pytest.mark.asyncio
    async def test_unsubscribe_incorrect_channel(self, ws_connection, get_schemas, channel_type, wrong_channel):
        await ws_connection.send(
            wrong_channel.replace("$EVENT", EventName.UNSUBSCRIBE).replace("$CHANNEL_TYPE", channel_type)
        )
        msgs = await ws_connection.wait_for_data()
        BasicAssertions.check_equal(len(msgs), 1)
        msg = msgs[0]
        Schema.validate_schema(msg, get_schemas["subscribe_success_schema"])
        data = json.loads(msg)
        BasicAssertions.check_equal(data["event"], EventStatus.SUCCESS_UNSUBSCRIPTION)
        BasicAssertions.check_sub_in_full(data["channel"], channel_type)

    @pytest.mark.asyncio
    async def test_unsubscribe_incorrect_event(self, ws_connection, get_schemas, channel_type, wrong_event):
        random_market = ModifyElements.get_random_elements(MARKETS)
        channel = ModifyElements.create_channel(channel_type, random_market)
        await ws_connection.send(wrong_event.replace("$EVENT", EventName.UNSUBSCRIBE).replace("$CHANNEL", channel))
        msgs = await ws_connection.wait_for_data()
        BasicAssertions.check_equal(len(msgs), 1)
        msg = msgs[0]
        Schema.validate_schema(msg, get_schemas["subscribe_success_schema"])
        data = json.loads(msg)
        BasicAssertions.check_equal(data["event"], "")
        BasicAssertions.check_equal(data["channel"], channel)

    @pytest.mark.asyncio
    async def test_unsubscribe_incorrect_event_data(self, ws_connection, get_schemas, channel_type, wrong_data_event):
        random_market = ModifyElements.get_random_elements(MARKETS)
        channel = ModifyElements.create_channel(channel_type, random_market)
        await ws_connection.send(wrong_data_event.replace("$UN", "un").replace("$CHANNEL", channel))
        msgs = await ws_connection.wait_for_data()
        BasicAssertions.check_equal(len(msgs), 1)
        msg = msgs[0]
        Schema.validate_schema(msg, get_schemas["subscribe_success_schema"])
        data = json.loads(msg)
        BasicAssertions.check_equal(data["channel"], channel)
