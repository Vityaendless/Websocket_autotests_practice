import json

import pytest
import asyncio

from auxiliary.helpers.schemas import Schema
from auxiliary.helpers.assertions import BasicAssertions
from auxiliary.helpers.constants.channel_info import (ChannelTypes, EventStatus, EventName, DataMessage,
                                                      TYPES_OF_CHANNELS)
from auxiliary.helpers.data.wrong_jsons import (INVALID_JSONS, BAD_SUBSCRIPTION, WRONG_CHANNELS)
from auxiliary.helpers.constants.connection_info import Connection
from auxiliary.helpers.data.markets import MARKETS
from auxiliary.helpers.help_functions import ModifyElements


class TestCommonConnections:
    @pytest.mark.asyncio
    async def test_subscribe_unsubscribe(self, ws_connection, channel_type, random_market):
        channel = ModifyElements.create_channel(channel_type, random_market)
        await ws_connection.send(json.dumps({"event": EventName.SUBSCRIBE, "data": {"channel": channel}}))
        msgs_before = await ws_connection.wait_for_data(n=5, timeout=10)
        BasicAssertions.check_more_than(len(msgs_before), 1)
        await ws_connection.send(json.dumps({"event": EventName.UNSUBSCRIBE, "data": {"channel": channel}}))
        msgs_unsub = await ws_connection.wait_for_data(n=1)
        BasicAssertions.check_equal(len(msgs_unsub), 1)
        msg_unsub = msgs_unsub[0]
        BasicAssertions.check_equal(json.loads(msg_unsub).get("event"), EventStatus.SUCCESS_UNSUBSCRIPTION)
        msgs_after = await ws_connection.wait_for_silence(timeout=10)
        BasicAssertions.check_equal(len(msgs_after), 0)

    @pytest.mark.asyncio
    async def test_only_subscribe(self, ws_connection, channel_type, random_market):
        channel = ModifyElements.create_channel(channel_type, random_market)
        await ws_connection.send(json.dumps({"event": EventName.SUBSCRIBE, "data": {"channel": channel}}))
        msgs_before = await ws_connection.wait_for_data(n=5, timeout=15)
        BasicAssertions.check_more_than(len(msgs_before), 1)
        BasicAssertions.check_equal(json.loads(msgs_before[0]).get("event"), EventStatus.SUCCESS_SUBSCRIPTION)
        for msg in msgs_before[1:]:
            BasicAssertions.check_not_equal(json.loads(msg).get("event"), EventStatus.SUCCESS_UNSUBSCRIPTION)

    @pytest.mark.asyncio
    async def test_only_unsubscribe(self, ws_connection, channel_type, random_market):
        channel = ModifyElements.create_channel(channel_type, random_market)
        await ws_connection.send(json.dumps({"event": EventName.UNSUBSCRIBE, "data": {"channel": channel}}))
        msgs_unsub = await ws_connection.wait_for_data(n=1)
        BasicAssertions.check_equal(len(msgs_unsub), 1)
        msg_unsub = msgs_unsub[0]
        BasicAssertions.check_equal(json.loads(msg_unsub).get("event"), EventStatus.SUCCESS_UNSUBSCRIPTION)
        msgs_after = await ws_connection.wait_for_silence(timeout=10)
        BasicAssertions.check_equal(len(msgs_after), 0)

    @pytest.mark.asyncio
    async def test_subscribe_err_unsubscribe(self, ws_connection, channel_type, random_market, random_err_msg):
        channel = ModifyElements.create_channel(channel_type, random_market)
        await ws_connection.send(json.dumps({"event": EventName.SUBSCRIBE, "data": {"channel": channel}}))
        msgs_before = await ws_connection.wait_for_data(n=5, timeout=15)
        BasicAssertions.check_more_than(len(msgs_before), 1)
        BasicAssertions.check_equal(json.loads(msgs_before[0]).get("event"), EventStatus.SUCCESS_SUBSCRIPTION)
        await ws_connection.send(random_err_msg(EventName.UNSUBSCRIBE, channel))
        msgs_err = await ws_connection.wait_for_data(n=5, timeout=15)
        BasicAssertions.check_more_than(len(msgs_err), 1)
        has_error = any(json.loads(msg).get("event") == EventStatus.ERROR for msg in msgs_err)
        BasicAssertions.check_equal(has_error, True)

    @pytest.mark.asyncio
    async def test_err_subscribe_unsubscribe(self, ws_connection, channel_type, random_market, random_err_msg):
        channel = ModifyElements.create_channel(channel_type, random_market)
        await ws_connection.send(random_err_msg(EventName.SUBSCRIBE, channel))
        msgs_err = await ws_connection.wait_for_data(n=1)
        BasicAssertions.check_equal(len(msgs_err), 1)
        msg_err = msgs_err[0]
        BasicAssertions.check_equal(json.loads(msg_err).get("event"), EventStatus.ERROR)
        msgs_before = await ws_connection.wait_for_silence(timeout=10)
        BasicAssertions.check_equal(len(msgs_before), 0)
        await ws_connection.send(json.dumps({"event": EventName.UNSUBSCRIBE, "data": {"channel": channel}}))
        msgs_unsub = await ws_connection.wait_for_data(n=1)
        BasicAssertions.check_equal(len(msgs_unsub), 1)
        msg_unsub = msgs_unsub[0]
        BasicAssertions.check_equal(json.loads(msg_unsub).get("event"), EventStatus.SUCCESS_UNSUBSCRIPTION)
        msgs_after = await ws_connection.wait_for_silence(timeout=10)
        BasicAssertions.check_equal(len(msgs_after), 0)

    @pytest.mark.asyncio
    async def test_only_err_subscribe(self, ws_connection, channel_type, random_market, random_err_msg):
        channel = ModifyElements.create_channel(channel_type, random_market)
        await ws_connection.send(random_err_msg(EventName.SUBSCRIBE, channel))
        msgs_err = await ws_connection.wait_for_data(n=1)
        BasicAssertions.check_equal(len(msgs_err), 1)
        msg_err = msgs_err[0]
        BasicAssertions.check_equal(json.loads(msg_err).get("event"), EventStatus.ERROR)
        msgs_after = await ws_connection.wait_for_silence(timeout=10)
        BasicAssertions.check_equal(len(msgs_after), 0)

    @pytest.mark.asyncio
    async def test_only_err_unsubscribe(self, ws_connection, channel_type, random_market, random_err_msg):
        channel = ModifyElements.create_channel(channel_type, random_market)
        await ws_connection.send(random_err_msg(EventName.UNSUBSCRIBE, channel))
        msgs_err = await ws_connection.wait_for_data(n=1)
        BasicAssertions.check_equal(len(msgs_err), 1)
        msg_err = msgs_err[0]
        BasicAssertions.check_equal(json.loads(msg_err).get("event"), EventStatus.ERROR)
        msgs_after = await ws_connection.wait_for_silence(timeout=10)
        BasicAssertions.check_equal(len(msgs_after), 0)

    @pytest.mark.asyncio
    async def test_subscribe_err_data_unsubscribe(self, ws_connection, channel_type, random_market, random_err_data):
        channel = ModifyElements.create_channel(channel_type, random_market)
        await ws_connection.send(json.dumps({"event": EventName.SUBSCRIBE, "data": {"channel": channel}}))
        msgs_before = await ws_connection.wait_for_data(n=5, timeout=15)
        BasicAssertions.check_more_than(len(msgs_before), 1)
        BasicAssertions.check_equal(json.loads(msgs_before[0]).get("event"), EventStatus.SUCCESS_SUBSCRIPTION)
        await ws_connection.send(random_err_data(EventName.UNSUBSCRIBE, channel, channel_type))
        msgs_err = await ws_connection.wait_for_data(n=5, timeout=15)
        BasicAssertions.check_more_than(len(msgs_err), 1)
        has_channel = any(
            json.loads(msg).get("channel") is not None
            and channel_type in json.loads(msg).get("channel")
            for msg in msgs_err
        )
        BasicAssertions.check_equal(has_channel, True)

    @pytest.mark.asyncio
    async def test_err_data_subscribe_unsubscribe(self, ws_connection, channel_type, random_market, random_err_data):
        channel = ModifyElements.create_channel(channel_type, random_market)
        await ws_connection.send(random_err_data(EventName.SUBSCRIBE, channel, channel_type))
        msgs_err = await ws_connection.wait_for_data(n=1)
        BasicAssertions.check_equal(len(msgs_err), 1)
        msg_err = msgs_err[0]
        BasicAssertions.check_sub_in_full(json.loads(msg_err).get("channel"), channel_type)
        msgs_before = await ws_connection.wait_for_silence(timeout=10)
        BasicAssertions.check_equal(len(msgs_before), 0)
        await ws_connection.send(json.dumps({"event": EventName.UNSUBSCRIBE, "data": {"channel": channel}}))
        msgs_unsub = await ws_connection.wait_for_data(n=1)
        BasicAssertions.check_equal(len(msgs_unsub), 1)
        msg_unsub = msgs_unsub[0]
        BasicAssertions.check_equal(json.loads(msg_unsub).get("event"), EventStatus.SUCCESS_UNSUBSCRIPTION)
        msgs_after = await ws_connection.wait_for_silence(timeout=10)
        BasicAssertions.check_equal(len(msgs_after), 0)

    @pytest.mark.asyncio
    async def test_only_err_data_subscribe(self, ws_connection, channel_type, random_market, random_err_data):
        channel = ModifyElements.create_channel(channel_type, random_market)
        await ws_connection.send(random_err_data(EventName.SUBSCRIBE, channel, channel_type))
        msgs_err = await ws_connection.wait_for_data(n=1)
        BasicAssertions.check_equal(len(msgs_err), 1)
        msg_err = msgs_err[0]
        BasicAssertions.check_sub_in_full(json.loads(msg_err).get("channel"), channel_type)
        msgs_after = await ws_connection.wait_for_silence(timeout=10)
        BasicAssertions.check_equal(len(msgs_after), 0)

    @pytest.mark.asyncio
    async def test_only_err_data_unsubscribe(self, ws_connection, channel_type, random_market, random_err_data):
        channel = ModifyElements.create_channel(channel_type, random_market)
        await ws_connection.send(random_err_data(EventName.UNSUBSCRIBE, channel, channel_type))
        msgs_err = await ws_connection.wait_for_data(n=1)
        BasicAssertions.check_equal(len(msgs_err), 1)
        msg_err = msgs_err[0]
        BasicAssertions.check_sub_in_full(json.loads(msg_err).get("channel"), channel_type)
        msgs_after = await ws_connection.wait_for_silence(timeout=10)
        BasicAssertions.check_equal(len(msgs_after), 0)
