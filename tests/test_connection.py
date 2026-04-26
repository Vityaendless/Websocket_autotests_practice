import json

import pytest
import asyncio

from auxiliary.helpers.schemas import Schema
from auxiliary.helpers.assertions import BasicAssertions
from auxiliary.helpers.constants.channel_info import (ChannelTypes, EventStatus, EventName, DataMessage,
                                                      TYPES_OF_CHANNELS)
from auxiliary.helpers.constants.connection_info import Connection
from auxiliary.helpers.data.markets import MARKETS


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
            for _ in range(5):
                try:
                    msg = await asyncio.wait_for(automator.ws.recv(), timeout=5)
                    print(msg)
                    if json.loads(msg).get("event") == EventStatus.SUCCESS_UNSUBSCRIPTION:
                        unsub_not_confirmed = False
                        break
                except asyncio.TimeoutError:
                    print("Unsubscription confirmation not received")
                    break
            assert unsub_not_confirmed, "Unsubscription confirmation received in stream"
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
