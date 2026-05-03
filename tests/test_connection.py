import json
import pytest
import asyncio

from auxiliary.helpers.assertions import BasicAssertions
from auxiliary.helpers.constants.channel_info import EventStatus, EventName, TYPES_OF_CHANNELS
from auxiliary.helpers.constants.connection_info import Connection
from auxiliary.helpers.help_functions import ModifyElements
from auxiliary.automator import Automator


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

    @pytest.mark.asyncio
    async def test_many_subscribes_at_the_same_time(self, ws_connection, random_market):
        first_channel_type = ModifyElements.get_random_elements(TYPES_OF_CHANNELS)
        second_channel_type = ModifyElements.get_random_different(TYPES_OF_CHANNELS, first_channel_type)
        first_channel = ModifyElements.create_channel(first_channel_type, random_market)
        second_channel = ModifyElements.create_channel(second_channel_type, random_market)
        await ws_connection.send(json.dumps({"event": EventName.SUBSCRIBE, "data": {"channel": first_channel}}))
        await ws_connection.send(json.dumps({"event": EventName.SUBSCRIBE, "data": {"channel": second_channel}}))
        msgs = await ws_connection.wait_for_data(n=10, timeout=60)
        all_valid = all(
            json.loads(msg).get("channel") in (first_channel, second_channel)
            for msg in msgs
        )
        BasicAssertions.check_equal(all_valid, True)
        msgs_filtered = [msg for msg in msgs if json.loads(msg).get("event") != EventStatus.SUCCESS_SUBSCRIPTION]
        has_first = any(json.loads(msg).get("channel") == first_channel for msg in msgs_filtered)
        has_second = any(json.loads(msg).get("channel") == second_channel for msg in msgs_filtered)
        BasicAssertions.check_equal(has_first, True)
        BasicAssertions.check_equal(has_second, True)

    @pytest.mark.asyncio
    async def test_many_subscribes_one_unsubscribe_at_the_same_time(
            self, ws_connection, random_channel_type, random_diff_channel_type, random_market
    ):
        first_channel = ModifyElements.create_channel(random_channel_type, random_market)
        second_channel = ModifyElements.create_channel(random_diff_channel_type, random_market)
        await ws_connection.send(json.dumps({"event": EventName.SUBSCRIBE, "data": {"channel": first_channel}}))
        await ws_connection.send(json.dumps({"event": EventName.SUBSCRIBE, "data": {"channel": second_channel}}))
        await ws_connection.send(json.dumps({"event": EventName.UNSUBSCRIBE, "data": {"channel": first_channel}}))
        msgs = await ws_connection.wait_for_data(n=15, timeout=60)
        msgs_filtered = [msg for msg in msgs if json.loads(msg).get("event")
                         not in (EventStatus.SUCCESS_SUBSCRIPTION, EventStatus.SUCCESS_UNSUBSCRIPTION)]
        all_valid = all(
            json.loads(msg).get("channel") == second_channel
            for msg in msgs_filtered
        )
        BasicAssertions.check_equal(all_valid, True)
        has_second = any(json.loads(msg).get("channel") == second_channel for msg in msgs_filtered)
        BasicAssertions.check_equal(has_second, True)

    @pytest.mark.asyncio
    async def test_many_subscribes_to_one_channel(self, ws_connection, random_channel_type, random_market):
        channel = ModifyElements.create_channel(random_channel_type, random_market)
        await ws_connection.send(json.dumps({"event": EventName.SUBSCRIBE, "data": {"channel": channel}}))
        await ws_connection.send(json.dumps({"event": EventName.SUBSCRIBE, "data": {"channel": channel}}))
        msgs = await ws_connection.wait_for_data(n=10, timeout=60)
        msgs_filtered = [msg for msg in msgs if json.loads(msg).get("event") != EventStatus.SUCCESS_SUBSCRIPTION]
        BasicAssertions.check_more_than(len(msgs_filtered), 0)
        all_valid = all(json.loads(msg).get("channel") == channel for msg in msgs_filtered)
        BasicAssertions.check_equal(all_valid, True)
        msgs_set = set(msgs_filtered)
        BasicAssertions.check_equal(len(msgs_set), len(msgs_filtered))

    @pytest.mark.asyncio
    async def test_only_connect(self, ws_connection):
        msgs = await ws_connection.wait_for_silence(timeout=10)
        BasicAssertions.check_equal(len(msgs), 0)

    @pytest.mark.asyncio
    async def test_close_without_unsubscribe(self, automator, get_ws_url, random_channel_type, random_market):
        channel = ModifyElements.create_channel(random_channel_type, random_market)
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(json.dumps({"event": EventName.SUBSCRIBE, "data": {"channel": channel}}))
            msgs_before = await automator.ws.wait_for_data(n=5, timeout=15)
            BasicAssertions.check_more_than(len(msgs_before), 1)
            await automator.ws.close()
            BasicAssertions.check_equal(automator.ws.conn.state.name, Connection.CLOSED)
            with pytest.raises(Exception):
                await automator.ws.recv()
        finally:
            if automator.ws.conn.state.name != Connection.CLOSED:
                await automator.ws.close()

    @pytest.mark.asyncio
    async def test_same_channel_two_connections(self, automator, get_ws_url, random_channel_type, random_market):
        channel = ModifyElements.create_channel(random_channel_type, random_market)
        automator2 = Automator()
        await automator.ws.connect(get_ws_url)
        await automator2.ws.connect(get_ws_url)
        try:
            await asyncio.gather(
                automator.ws.send(json.dumps({"event": EventName.SUBSCRIBE, "data": {"channel": channel}})),
                automator2.ws.send(json.dumps({"event": EventName.SUBSCRIBE, "data": {"channel": channel}}))
            )
            msgs1, msgs2 = await asyncio.gather(
                automator.ws.wait_for_data(n=5, timeout=15),
                automator2.ws.wait_for_data(n=5, timeout=15)
            )
            BasicAssertions.check_more_than(len(msgs1), 1)
            BasicAssertions.check_more_than(len(msgs2), 1)
        finally:
            await automator.ws.close()
            await automator2.ws.close()
