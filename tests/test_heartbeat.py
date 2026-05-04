import pytest

from auxiliary.helpers.assertions import BasicAssertions
from auxiliary.helpers.constants.channel_info import EventStatus, EventName, DataMessage
from auxiliary.helpers.constants.connection_info import Connection
from auxiliary.helpers.help_functions import MessageFunctions
from auxiliary.helpers.schemas import Schema


class TestHeartbeat:
    @pytest.mark.asyncio
    async def test_success_heartbeat(self, automator, get_ws_url, get_schemas):
        await automator.ws.connect(get_ws_url)
        try:
            BasicAssertions.check_equal(automator.ws.conn.state.name, Connection.OPEN)
            await automator.ws.send(MessageFunctions.create_success_msg(EventName.HEARTBEAT))
            msgs = await automator.ws.wait_for_data()
            BasicAssertions.check_equal(len(msgs), 1)
            msg = msgs[0]
            Schema.validate_schema(msg, get_schemas["heartbeat_success_schema"])
            data = MessageFunctions.parse_msg(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.HEARTBEAT)
            BasicAssertions.check_equal(data["data"]["status"], "success")
            BasicAssertions.check_equal(data["channel"], "")
        finally:
            await automator.ws.close()
            BasicAssertions.check_equal(automator.ws.conn.state.name, Connection.CLOSED)

    @pytest.mark.asyncio
    async def test_heartbeat_invalid_json(self, ws_connection, get_schemas, invalid_hb_json):
        await ws_connection.send(invalid_hb_json)
        msgs = await ws_connection.wait_for_data()
        BasicAssertions.check_equal(len(msgs), 1)
        msg = msgs[0]
        Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
        data = MessageFunctions.parse_msg(msg)
        BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
        BasicAssertions.check_equal(data["data"]["message"], DataMessage.INCORRECT_JSON)
        BasicAssertions.check_equal(data["channel"], "")

    @pytest.mark.asyncio
    async def test_heartbeat_bad_subscription(self, ws_connection, get_schemas, bad_subscription_hb):
        await ws_connection.send(bad_subscription_hb)
        msgs = await ws_connection.wait_for_data()
        BasicAssertions.check_equal(len(msgs), 1)
        msg = msgs[0]
        Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
        data = MessageFunctions.parse_msg(msg)
        BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
        BasicAssertions.check_equal(data["data"]["message"], DataMessage.BAD_SUBSCRIPTION)
        BasicAssertions.check_equal(data["channel"], "")
