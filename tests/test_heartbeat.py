import json
import pytest
import asyncio

from auxiliary.helpers.schemas import Schema
from auxiliary.helpers.assertions import BasicAssertions
from auxiliary.helpers.constants.channel_info import ChannelTypes, EventStatus, EventName, DataMessage
from auxiliary.helpers.constants.connection_info import Connection


class TestHeartbeat:

    @pytest.mark.asyncio
    async def test_success_heartbeat(self, automator, get_ws_url, get_schemas):
        await automator.ws.connect(get_ws_url)
        try:
            BasicAssertions.check_equal(automator.ws.conn.state.name, Connection.OPEN)
            await automator.ws.send(json.dumps({"event": EventName.HEARTBEAT}))
            messages = []
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    messages.append(msg)
                except asyncio.TimeoutError:
                    print("There's only heartbeat, without any data")
                    break
            assert len(messages) == 1, f'Data in incorrect channel: {messages}'
            Schema.validate_schema(messages[0], get_schemas["heartbeat_success_schema"])
            data = json.loads(messages[0])
            BasicAssertions.check_equal(data["event"], EventStatus.HEARTBEAT)
            BasicAssertions.check_equal(data["data"]["status"], "success")
            BasicAssertions.check_equal(data["channel"], "")
        finally:
            await automator.ws.close()
            BasicAssertions.check_equal(automator.ws.conn.state.name, Connection.CLOSED)

    @pytest.mark.asyncio
    async def test_heartbeat_invalid_json(self, automator, get_ws_url, get_schemas, invalid_hb_json):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(invalid_hb_json)
            messages = []
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    messages.append(msg)
                except asyncio.TimeoutError:
                    print("There's only heartbeat, without any data")
                    break
            assert len(messages) == 1, f'Data in incorrect event: {messages}'
            Schema.validate_schema(messages[0], get_schemas["wrong_json_schema"])
            data = json.loads(messages[0])
            BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
            BasicAssertions.check_equal(data["data"]["message"], DataMessage.INCORRECT_JSON)
            BasicAssertions.check_equal(data["channel"], "")
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_heartbeat_bad_subscription(self, automator, get_ws_url, get_schemas, bad_subscription_hb):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(bad_subscription_hb)
            messages = []
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    messages.append(msg)
                except asyncio.TimeoutError:
                    print("There's only heartbeat, without any data")
                    break
            assert len(messages) == 1, f'Data in incorrect event: {messages}'
            Schema.validate_schema(messages[0], get_schemas["wrong_json_schema"])
            data = json.loads(messages[0])
            BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
            BasicAssertions.check_equal(data["data"]["message"], DataMessage.BAD_SUBSCRIPTION)
            BasicAssertions.check_equal(data["channel"], "")
        finally:
            await automator.ws.close()
