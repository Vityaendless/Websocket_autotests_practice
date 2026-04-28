import json

import pytest
import asyncio

from auxiliary.helpers.schemas import Schema
from auxiliary.helpers.assertions import BasicAssertions
from auxiliary.helpers.constants.channel_info import (ChannelTypes, EventStatus, EventName, DataMessage,
                                                      TYPES_OF_CHANNELS)
from auxiliary.helpers.data.wrong_jsons import (INVALID_JSONS, BAD_SUBSCRIPTION, INVALID_CHANNEL_OB, WRONG_CHANNELS)
from auxiliary.helpers.constants.connection_info import Connection
from auxiliary.helpers.data.markets import MARKETS
from auxiliary.helpers.help_functions import ModifyElements


class TestCommonConnections:

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_subscribe_unsubscribe(self, automator, get_ws_url, channel_type, market):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(json.dumps({
                "event": EventName.SUBSCRIBE,
                "data": {
                    "channel": channel
                }
            }))
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only subscription, without any data")
                    break
            await automator.ws.send(json.dumps({
                "event": EventName.UNSUBSCRIBE,
                "data": {
                    "channel": channel
                }
            }))
            unsub_confirmed = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    if json.loads(msg).get("event") == EventStatus.SUCCESS_UNSUBSCRIPTION:
                        unsub_confirmed = True
                        break
                except asyncio.TimeoutError:
                    print("Unsubscription confirmation not received")
                    break
            assert unsub_confirmed, "Unsubscription confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    messages_after.append(msg_after)
                except asyncio.TimeoutError:
                    print("There's only unsubscription, without any data")
                    break
            print(messages_after)
            assert len(messages_after) == 0, f"Was data after unsubscription: {messages_after}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_only_subscribe(self, automator, get_ws_url, channel_type, market):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(json.dumps({
                "event": EventName.SUBSCRIBE,
                "data": {
                    "channel": channel
                }
            }))
            unsub_not_confirmed = True
            messages_after = []
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    messages_after.append(msg)
                    if json.loads(msg).get("event") == EventStatus.SUCCESS_UNSUBSCRIPTION:
                        unsub_not_confirmed = False
                        break
                except asyncio.TimeoutError:
                    print("Unsubscription confirmation not received")
                    break
            assert unsub_not_confirmed, "Unsubscription confirmation received in stream"
            assert len(messages_after) > 0, f"Wasn't data after unsubscription: {messages_after}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_only_unsubscribe(self, automator, get_ws_url, channel_type, market):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(json.dumps({
                "event": EventName.UNSUBSCRIBE,
                "data": {
                    "channel": channel
                }
            }))
            unsub_confirmed = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    if json.loads(msg).get("event") == EventStatus.SUCCESS_UNSUBSCRIPTION:
                        unsub_confirmed = True
                        break
                except asyncio.TimeoutError:
                    print("Unsubscription confirmation not received")
                    break
            assert unsub_confirmed, "Unsubscription confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    messages_after.append(msg_after)
                except asyncio.TimeoutError:
                    print("There's only unsubscription, without any data")
                    break
            print(messages_after)
            assert len(messages_after) == 0, f"Was data after unsubscription: {messages_after}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_correct_subscribe_invalid_json_unsubscribe(self, automator, get_ws_url, channel_type, market):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(json.dumps({
                "event": EventName.SUBSCRIBE,
                "data": {
                    "channel": channel
                }
            }))
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only subscription, without any data")
                    break
            await automator.ws.send(INVALID_JSONS[0]
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL", channel))
            is_error = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) > 0, f"Wasn't data after unsubscription: {messages_after}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_correct_subscribe_bad_subscription_unsubscribe(self, automator, get_ws_url, channel_type, market):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(json.dumps({
                "event": EventName.SUBSCRIBE,
                "data": {
                    "channel": channel
                }
            }))
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only subscription, without any data")
                    break
            await automator.ws.send(BAD_SUBSCRIPTION[4]
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) > 0, f"Wasn't data after unsubscription: {messages_after}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_correct_subscribe_invalid_channel_unsubscribe(self, automator, get_ws_url, channel_type, market):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(json.dumps({
                "event": EventName.SUBSCRIBE,
                "data": {
                    "channel": channel
                }
            }))
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only subscription, without any data")
                    break
            await automator.ws.send(INVALID_CHANNEL_OB[0].replace("$EVENT", EventName.UNSUBSCRIBE))
            is_error = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) > 0, f"Wasn't data after unsubscription: {messages_after}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_correct_subscribe_incorrect_channel_unsubscribe(self, automator, get_ws_url, channel_type, market):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(json.dumps({
                "event": EventName.SUBSCRIBE,
                "data": {
                    "channel": channel
                }
            }))
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only subscription, without any data")
                    break
            await automator.ws.send(WRONG_CHANNELS[0]
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.SUCCESS_UNSUBSCRIPTION:
                        is_error = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) > 0, f"Wasn't data after unsubscription: {messages_after}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_correct_subscribe_incorrect_event_unsubscribe(self, automator, get_ws_url, channel_type, market):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(json.dumps({
                "event": EventName.SUBSCRIBE,
                "data": {
                    "channel": channel
                }
            }))
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only subscription, without any data")
                    break
            await automator.ws.send(
                '{"even": "{' + EventName.UNSUBSCRIBE + '", "data": {"channel": "' + channel + '"}}'
            )
            is_error = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == "":
                        is_error = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) > 0, f"Wasn't data after unsubscription: {messages_after}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_correct_subscribe_incorrect_event_data_unsubscribe(
            self, automator, get_ws_url, channel_type, market
    ):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(json.dumps({
                "event": EventName.SUBSCRIBE,
                "data": {
                    "channel": channel
                }
            }))
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only subscription, without any data")
                    break
            await automator.ws.send(
                '{"event": "bts:unsubscrib", "data": {"channel": "' + channel + '"}}'
            )
            is_error = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == "bts:unsubscrib":
                        is_error = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) > 0, f"Wasn't data after unsubscription: {messages_after}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_to_first_unsubscribe_to_second_with_diff_market(self, automator, get_ws_url):
        mark = ModifyElements.get_random_elements(MARKETS)
        channel_type = ModifyElements.get_random_elements(TYPES_OF_CHANNELS)
        new_mark = ModifyElements.get_random_different(MARKETS, mark)
        channel = channel_type + "_" + mark
        new_channel = channel_type + "_" + new_mark
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(json.dumps({
                "event": EventName.SUBSCRIBE,
                "data": {
                    "channel": channel
                }
            }))
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only subscription, without any data")
                    break
            await automator.ws.send(json.dumps({
                "event": EventName.UNSUBSCRIBE,
                "data": {
                    "channel": new_channel
                }
            }))
            is_error = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.SUCCESS_UNSUBSCRIPTION:
                        is_error = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) > 0, f"Wasn't data after unsubscription: {messages_after}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_to_first_unsubscribe_to_second_with_diff_channel_type(self, automator, get_ws_url):
        mark = ModifyElements.get_random_elements(MARKETS)
        channel_type = ModifyElements.get_random_elements(TYPES_OF_CHANNELS)
        new_channel_type = ModifyElements.get_random_different(TYPES_OF_CHANNELS, channel_type)
        channel = channel_type + "_" + mark
        new_channel = new_channel_type + "_" + mark
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(json.dumps({
                "event": EventName.SUBSCRIBE,
                "data": {
                    "channel": channel
                }
            }))
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only subscription, without any data")
                    break
            await automator.ws.send(json.dumps({
                "event": EventName.UNSUBSCRIBE,
                "data": {
                    "channel": new_channel
                }
            }))
            is_error = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.SUCCESS_UNSUBSCRIPTION:
                        is_error = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) > 0, f"Wasn't data after unsubscription: {messages_after}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_invalid_json_subscribe_invalid_json_unsubscribe(self, automator, get_ws_url, channel_type, market):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(INVALID_JSONS[0]
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL", channel))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(INVALID_JSONS[0]
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL", channel))
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_invalid_json_subscribe_bad_subscription_unsubscribe(self, automator, get_ws_url, channel_type, market):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(INVALID_JSONS[0]
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL", channel))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(BAD_SUBSCRIPTION[4]
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_invalid_json_subscribe_invalid_channel_unsubscribe(self, automator, get_ws_url, channel_type, market):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(INVALID_JSONS[0]
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL", channel))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(INVALID_CHANNEL_OB[0].replace("$EVENT", EventName.UNSUBSCRIBE))
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_invalid_json_subscribe_incorrect_channel_unsubscribe(self, automator, get_ws_url, channel_type, market):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(INVALID_JSONS[0]
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL", channel))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(WRONG_CHANNELS[0]
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.SUCCESS_UNSUBSCRIPTION:
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_invalid_json_subscribe_incorrect_event_unsubscribe(self, automator, get_ws_url, channel_type, market):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(INVALID_JSONS[0]
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL", channel))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(
                '{"even": "{' + EventName.UNSUBSCRIBE + '", "data": {"channel": "' + channel + '"}}'
            )
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == "":
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_invalid_json_subscribe_incorrect_event_data_unsubscribe(
            self, automator, get_ws_url, channel_type, market
    ):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(INVALID_JSONS[0]
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL", channel))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(
                '{"event": "bts:unsubscrib", "data": {"channel": "' + channel + '"}}'
            )
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == "bts:unsubscrib":
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_bad_subscription_subscribe_invalid_json_unsubscribe(self, automator, get_ws_url, channel_type, market):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(BAD_SUBSCRIPTION[4]
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(INVALID_JSONS[0]
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL", channel))
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_bad_subscription_subscribe_bad_subscription_unsubscribe(self, automator, get_ws_url, channel_type):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(BAD_SUBSCRIPTION[4]
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(BAD_SUBSCRIPTION[4]
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_bad_subscription_subscribe_invalid_channel_unsubscribe(self, automator, get_ws_url, channel_type):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(BAD_SUBSCRIPTION[4]
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(INVALID_CHANNEL_OB[0].replace("$EVENT", EventName.UNSUBSCRIBE))
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_bad_subscription_subscribe_incorrect_channel_unsubscribe(self, automator, get_ws_url, channel_type):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(BAD_SUBSCRIPTION[4]
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(WRONG_CHANNELS[0]
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.SUCCESS_UNSUBSCRIPTION:
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_bad_subscription_subscribe_incorrect_event_unsubscribe(self, automator, get_ws_url, channel_type, market):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(BAD_SUBSCRIPTION[4]
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(
                '{"even": "{' + EventName.UNSUBSCRIBE + '", "data": {"channel": "' + channel + '"}}'
            )
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == "":
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_bad_subscription_subscribe_incorrect_event_data_unsubscribe(
            self, automator, get_ws_url, channel_type, market
    ):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(BAD_SUBSCRIPTION[4]
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(
                '{"event": "bts:unsubscrib", "data": {"channel": "' + channel + '"}}'
            )
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == "bts:unsubscrib":
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_invalid_channel_subscribe_invalid_json_unsubscribe(self, automator, get_ws_url, channel_type, market):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(INVALID_CHANNEL_OB[0].replace("$EVENT", EventName.SUBSCRIBE))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(INVALID_JSONS[0]
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL", channel))
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_invalid_channel_subscribe_bad_subscription_unsubscribe(self, automator, get_ws_url, channel_type):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(INVALID_CHANNEL_OB[0].replace("$EVENT", EventName.SUBSCRIBE))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(BAD_SUBSCRIPTION[4]
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_invalid_channel_subscribe_invalid_channel_unsubscribe(self, automator, get_ws_url, channel_type):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(INVALID_CHANNEL_OB[0].replace("$EVENT", EventName.SUBSCRIBE))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(INVALID_CHANNEL_OB[0].replace("$EVENT", EventName.UNSUBSCRIBE))
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_invalid_channel_subscribe_incorrect_channel_unsubscribe(self, automator, get_ws_url, channel_type):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(INVALID_CHANNEL_OB[0].replace("$EVENT", EventName.SUBSCRIBE))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(WRONG_CHANNELS[0]
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.SUCCESS_UNSUBSCRIPTION:
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_invalid_channel_subscribe_incorrect_event_unsubscribe(self, automator, get_ws_url, channel_type, market):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(INVALID_CHANNEL_OB[0].replace("$EVENT", EventName.SUBSCRIBE))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(
                '{"even": "{' + EventName.UNSUBSCRIBE + '", "data": {"channel": "' + channel + '"}}'
            )
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == "":
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_invalid_channel_subscribe_incorrect_event_data_unsubscribe(
            self, automator, get_ws_url, channel_type, market
    ):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(INVALID_CHANNEL_OB[0].replace("$EVENT", EventName.SUBSCRIBE))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(
                '{"event": "bts:unsubscrib", "data": {"channel": "' + channel + '"}}'
            )
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == "bts:unsubscrib":
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_incorrect_channel_subscribe_invalid_json_unsubscribe(self, automator, get_ws_url, channel_type, market):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(WRONG_CHANNELS[0]
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(INVALID_JSONS[0]
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL", channel))
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_incorrect_channel_subscribe_bad_subscription_unsubscribe(self, automator, get_ws_url, channel_type):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(WRONG_CHANNELS[0]
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(BAD_SUBSCRIPTION[4]
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_incorrect_channel_subscribe_invalid_channel_unsubscribe(self, automator, get_ws_url, channel_type):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(WRONG_CHANNELS[0]
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(INVALID_CHANNEL_OB[0].replace("$EVENT", EventName.UNSUBSCRIBE))
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_incorrect_channel_subscribe_incorrect_channel_unsubscribe(self, automator, get_ws_url, channel_type):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(WRONG_CHANNELS[0]
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(WRONG_CHANNELS[0]
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.SUCCESS_UNSUBSCRIPTION:
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_incorrect_channel_subscribe_incorrect_event_unsubscribe(self, automator, get_ws_url, channel_type, market):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(WRONG_CHANNELS[0]
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(
                '{"even": "{' + EventName.UNSUBSCRIBE + '", "data": {"channel": "' + channel + '"}}'
            )
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == "":
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("channel_type", TYPES_OF_CHANNELS)
    async def test_incorrect_channel_subscribe_incorrect_event_data_unsubscribe(
            self, automator, get_ws_url, channel_type, market
    ):
        channel = channel_type + "_" + market
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(WRONG_CHANNELS[0]
                                    .replace("$EVENT", EventName.UNSUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", channel_type))
            is_error_before = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.ERROR:
                        is_error_before = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_before, "Error confirmation not received in stream"
            messages_before = []
            for _ in range(5):
                try:
                    msg_before = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_before.append(msg_before)
                    print(msg_before)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_before)
            await automator.ws.send(
                '{"event": "bts:unsubscrib", "data": {"channel": "' + channel + '"}}'
            )
            is_error_after = False
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == "bts:unsubscrib":
                        is_error_after = True
                        break
                except asyncio.TimeoutError:
                    print("Error confirmation not received")
                    break
            assert is_error_after, "Error confirmation not received in stream"
            messages_after = []
            for _ in range(5):
                try:
                    msg_after = await asyncio.wait_for(automator.ws.recv(), timeout=10)
                    messages_after.append(msg_after)
                    print(msg_after)
                except asyncio.TimeoutError:
                    print("There's only error, without any data")
                    break
            print(messages_after)
            assert len(messages_after) + len(messages_before) == 0, f"Wasn't data: {messages_after}, {messages_before}"
        finally:
            await automator.ws.close()
