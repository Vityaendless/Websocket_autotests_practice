import pytest

from auxiliary.helpers.assertions import BasicAssertions, EventAssertions
from auxiliary.helpers.constants.channel_info import EventStatus, EventName, DataMessage
from auxiliary.helpers.constants.connection_info import Connection, Timeout
from auxiliary.helpers.help_functions import ModifyElements, MessageFunctions
from auxiliary.helpers.schemas import Schema


class TestSubscribe:
    @pytest.mark.asyncio
    async def test_success_subscribe(self, automator, get_ws_url, get_schemas, channel_type, market):
        channel = ModifyElements.create_channel(channel_type, market)
        await automator.ws.connect(get_ws_url)
        try:
            BasicAssertions.check_equal(automator.ws.conn.state.name, Connection.OPEN)
            await automator.ws.send(MessageFunctions.create_success_msg(EventName.SUBSCRIBE, channel))
            msgs = await automator.ws.wait_for_data()
            msg = msgs[0]
            Schema.validate_schema(msg, scheme=get_schemas["success_schema"])
            data = MessageFunctions.parse_msg(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.SUCCESS_SUBSCRIPTION)
            BasicAssertions.check_equal(data["channel"], channel)
        finally:
            await automator.ws.close()
            BasicAssertions.check_equal(automator.ws.conn.state.name, Connection.CLOSED)

    @pytest.mark.asyncio
    async def test_check_subscribe_data(self, ws_connection, channel_type, market):
        channel = ModifyElements.create_channel(channel_type, market)
        await ws_connection.send(MessageFunctions.create_success_msg(EventName.SUBSCRIBE, channel))
        msgs = await ws_connection.wait_for_data(n=3, timeout=Timeout.MEDIUM)
        BasicAssertions.check_more_than(len(msgs), 1)
        for msg in msgs[1:]:
            Schema.validate_schema(msg, channel_type=channel_type)
            data = MessageFunctions.parse_msg(msg)
            BasicAssertions.check_equal(data["channel"], channel)
            EventAssertions.check_event_by_type(data["event"], channel_type)

    @pytest.mark.asyncio
    async def test_subscribe_invalid_json(self, ws_connection, get_schemas, channel_type, invalid_json, random_market):
        channel = ModifyElements.create_channel(channel_type, random_market)
        await ws_connection.send(invalid_json.replace("$EVENT", EventName.SUBSCRIBE).replace("$CHANNEL", channel))
        msgs = await ws_connection.wait_for_data()
        BasicAssertions.check_equal(len(msgs), 1)
        msg = msgs[0]
        Schema.validate_schema(msg, scheme=get_schemas["wrong_json_schema"])
        data = MessageFunctions.parse_msg(msg)
        BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
        BasicAssertions.check_equal(data["data"]["message"], DataMessage.INCORRECT_JSON)
        BasicAssertions.check_not_equal(data["channel"], channel)

    @pytest.mark.asyncio
    async def test_subscribe_bad_subscription(
            self, ws_connection, get_schemas, channel_type, bad_subscription, random_market
    ):
        channel = ModifyElements.create_channel(channel_type, random_market)
        await ws_connection.send(bad_subscription.replace("$EVENT", EventName.SUBSCRIBE).replace("$CHANNEL", channel))
        msgs = await ws_connection.wait_for_data()
        BasicAssertions.check_equal(len(msgs), 1)
        msg = msgs[0]
        Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
        data = MessageFunctions.parse_msg(msg)
        BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
        BasicAssertions.check_equal(data["data"]["message"], DataMessage.BAD_SUBSCRIPTION)
        BasicAssertions.check_equal(data["channel"], "")

    @pytest.mark.asyncio
    async def test_subscribe_invalid_channel(self, ws_connection, get_schemas, invalid_channel):
        await ws_connection.send(invalid_channel.replace("$EVENT", EventName.SUBSCRIBE))
        msgs = await ws_connection.wait_for_data()
        BasicAssertions.check_equal(len(msgs), 1)
        msg = msgs[0]
        Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
        data = MessageFunctions.parse_msg(msg)
        BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
        BasicAssertions.check_equal(data["data"]["message"], DataMessage.INVALID_CHANNEL)
        BasicAssertions.check_equal(data["channel"], "")

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_channel(self, ws_connection, get_schemas, channel_type, wrong_channel):
        await ws_connection.send(
            wrong_channel.replace("$EVENT", EventName.SUBSCRIBE).replace("$CHANNEL_TYPE", channel_type)
        )
        msgs = await ws_connection.wait_for_data()
        BasicAssertions.check_equal(len(msgs), 1)
        msg = msgs[0]
        Schema.validate_schema(msg, get_schemas["success_schema"])
        data = MessageFunctions.parse_msg(msg)
        BasicAssertions.check_equal(data["event"], EventStatus.SUCCESS_SUBSCRIPTION)
        BasicAssertions.check_sub_in_full(data["channel"], channel_type)

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_event(
            self, ws_connection, get_schemas, channel_type, wrong_event, random_market
    ):
        channel = ModifyElements.create_channel(channel_type, random_market)
        await ws_connection.send(wrong_event.replace("$EVENT", EventName.SUBSCRIBE).replace("$CHANNEL", channel))
        msgs = await ws_connection.wait_for_data()
        BasicAssertions.check_equal(len(msgs), 1)
        msg = msgs[0]
        Schema.validate_schema(msg, get_schemas["success_schema"])
        data = MessageFunctions.parse_msg(msg)
        BasicAssertions.check_equal(data["event"], "")
        BasicAssertions.check_equal(data["channel"], channel)

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_event_data(
            self, ws_connection, get_schemas, channel_type, wrong_data_event, random_market
    ):
        channel = ModifyElements.create_channel(channel_type, random_market)
        await ws_connection.send(wrong_data_event.replace("$UN", "").replace("$CHANNEL", channel))
        msgs = await ws_connection.wait_for_data()
        BasicAssertions.check_equal(len(msgs), 1)
        msg = msgs[0]
        Schema.validate_schema(msg, get_schemas["success_schema"])
        BasicAssertions.check_equal(MessageFunctions.get_field(msg, "channel"), channel)
