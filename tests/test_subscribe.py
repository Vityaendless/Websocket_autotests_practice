import json
import pytest
import asyncio

from auxiliary.helpers.schemas import Schema
from auxiliary.helpers.assertions import BasicAssertions, EventAssertions
from auxiliary.helpers.constants.channel_info import ChannelTypes, EventStatus, EventName, DataMessage
from auxiliary.helpers.constants.connection_info import Connection
from auxiliary.helpers.data.markets import MARKETS
from auxiliary.helpers.help_functions import ModifyElements


class TestSubscribeOrderBook:
    @pytest.mark.asyncio
    async def test_success_subscribe(self, automator, get_ws_url, get_schemas, channel_type, market):
        channel = ModifyElements.create_channel(channel_type, market)
        await automator.ws.connect(get_ws_url)
        try:
            BasicAssertions.check_equal(automator.ws.conn.state.name, Connection.OPEN)
            await automator.ws.send(json.dumps({"event": EventName.SUBSCRIBE, "data": {"channel": channel}}))
            msgs = await automator.ws.wait_for_data()
            msg = msgs[0]
            Schema.validate_schema(msg, scheme=get_schemas["subscribe_success_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.SUCCESS_SUBSCRIPTION)
            BasicAssertions.check_equal(data["channel"], channel)
        finally:
            await automator.ws.close()
            BasicAssertions.check_equal(automator.ws.conn.state.name, Connection.CLOSED)

    @pytest.mark.asyncio
    async def test_check_subscribe_data(self, automator, get_ws_url, channel_type, market):
        channel = ModifyElements.create_channel(channel_type, market)
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(json.dumps({"event": EventName.SUBSCRIBE, "data": {"channel": channel}}))
            msgs = await automator.ws.wait_for_data(n=3, timeout=10)
            BasicAssertions.check_more_than(len(msgs), 1)
            for msg in msgs[1:]:
                Schema.validate_schema(msg, channel_type=channel_type)
                data = json.loads(msg)
                BasicAssertions.check_equal(data["channel"], channel)
                EventAssertions.check_event_by_type(data["event"], channel_type)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_invalid_json(self, automator, get_ws_url, get_schemas, channel_type, invalid_json):
        random_market = ModifyElements.get_random_elements(MARKETS)
        channel = ModifyElements.create_channel(channel_type, random_market)
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(invalid_json.replace("$EVENT", EventName.SUBSCRIBE).replace("$CHANNEL", channel))
            msgs = await automator.ws.wait_for_data()
            BasicAssertions.check_equal(len(msgs), 1)
            msg = msgs[0]
            Schema.validate_schema(msg, scheme=get_schemas["wrong_json_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
            BasicAssertions.check_equal(data["data"]["message"], DataMessage.INCORRECT_JSON)
            BasicAssertions.check_not_equal(data["channel"], channel)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_bad_subscription_order_book(self, automator, get_ws_url, get_schemas, bad_subscription):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(
                bad_subscription
                .replace("$EVENT", EventName.SUBSCRIBE)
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
    async def test_subscribe_invalid_channel_order_book(
            self, automator, get_ws_url, get_schemas, invalid_channel_order_book
    ):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(invalid_channel_order_book.replace("$EVENT", EventName.SUBSCRIBE))
            msg = await automator.ws.wait_for_data()
            Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
            BasicAssertions.check_equal(data["data"]["message"], DataMessage.INVALID_CHANNEL)
            BasicAssertions.check_equal(data["channel"], "")
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_channel_order_book(self, automator, get_ws_url, get_schemas, wrong_channel):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(
                wrong_channel
                .replace("$EVENT", EventName.SUBSCRIBE)
                .replace("$CHANNEL_TYPE", ChannelTypes.ORDER_BOOK)
            )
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
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.ORDER_BOOK)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_event_order_book(self, automator, get_ws_url, get_schemas, wrong_event):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_event
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", ChannelTypes.ORDER_BOOK))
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
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.ORDER_BOOK)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_event_data_order_book(self, automator, get_ws_url, get_schemas, wrong_data_event):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_data_event
                                    .replace("$UN", "")
                                    .replace("$CHANNEL_TYPE", ChannelTypes.ORDER_BOOK))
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
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.ORDER_BOOK)
        finally:
            await automator.ws.close()


class TestSubscribeLiveTrades:
    @pytest.mark.asyncio
    async def test_bad_subscription_live_trades(self, automator, get_ws_url, get_schemas, bad_subscription):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(
                bad_subscription
                .replace("$EVENT", EventName.SUBSCRIBE)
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
    async def test_subscribe_invalid_channel_live_trades(
            self, automator, get_ws_url, get_schemas, invalid_channel_live_trades
    ):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(invalid_channel_live_trades.replace("$EVENT", EventName.SUBSCRIBE))
            msg = await automator.ws.wait_for_data()
            Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
            BasicAssertions.check_equal(data["data"]["message"], DataMessage.INVALID_CHANNEL)
            BasicAssertions.check_equal(data["channel"], "")
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_channel_live_trades(self, automator, get_ws_url, get_schemas, wrong_channel):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_channel
                                    .replace("$EVENT", EventName.SUBSCRIBE)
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
            BasicAssertions.check_equal(data["event"], EventStatus.SUCCESS_SUBSCRIPTION)
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.LIVE_TRADES)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_event_live_trades(self, automator, get_ws_url, get_schemas, wrong_event):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_event
                                    .replace("$EVENT", EventName.SUBSCRIBE)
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
    async def test_subscribe_incorrect_event_data_live_trades(
            self, automator, get_ws_url, get_schemas, wrong_data_event
    ):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_data_event
                                    .replace("$UN", "")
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


class TestSubscribeLiveOrders:
    @pytest.mark.asyncio
    async def test_subscribe_bad_subscription_live_orders(self, automator, get_ws_url, get_schemas, bad_subscription):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(
                bad_subscription
                .replace("$EVENT", EventName.SUBSCRIBE)
                .replace("$CHANNEL_TYPE", ChannelTypes.LIVE_ORDERS)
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
    async def test_subscribe_invalid_channel_live_orders(
            self, automator, get_ws_url, get_schemas, invalid_channel_live_orders
    ):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(invalid_channel_live_orders.replace("$EVENT", EventName.SUBSCRIBE))
            msg = await automator.ws.wait_for_data()
            Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
            BasicAssertions.check_equal(data["data"]["message"], DataMessage.INVALID_CHANNEL)
            BasicAssertions.check_equal(data["channel"], "")
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_channel_live_orders(self, automator, get_ws_url, get_schemas, wrong_channel):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_channel
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", ChannelTypes.LIVE_ORDERS))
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
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.LIVE_ORDERS)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_event_live_orders(self, automator, get_ws_url, get_schemas, wrong_event):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_event
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", ChannelTypes.LIVE_ORDERS))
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
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.LIVE_ORDERS)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_event_data_live_orders(
            self, automator, get_ws_url, get_schemas, wrong_data_event
    ):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_data_event
                                    .replace("$UN", "")
                                    .replace("$CHANNEL_TYPE", ChannelTypes.LIVE_ORDERS))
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
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.LIVE_ORDERS)
        finally:
            await automator.ws.close()


class TestSubscribeDetailOrderBook:
    @pytest.mark.asyncio
    async def test_subscribe_bad_subscription_detail_order_book(
            self, automator, get_ws_url, get_schemas, bad_subscription
    ):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(
                bad_subscription
                .replace("$EVENT", EventName.SUBSCRIBE)
                .replace("$CHANNEL_TYPE", ChannelTypes.DETAIL_ORDER_BOOK)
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
    async def test_subscribe_invalid_channel_detail_order_book(
            self, automator, get_ws_url, get_schemas, invalid_channel_detail_order_book
    ):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(invalid_channel_detail_order_book.replace("$EVENT", EventName.SUBSCRIBE))
            msg = await automator.ws.wait_for_data()
            Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
            BasicAssertions.check_equal(data["data"]["message"], DataMessage.INVALID_CHANNEL)
            BasicAssertions.check_equal(data["channel"], "")
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_channel_detail_order_book(
            self, automator, get_ws_url, get_schemas, wrong_channel
    ):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_channel
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", ChannelTypes.DETAIL_ORDER_BOOK))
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
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.DETAIL_ORDER_BOOK)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_event_detail_order_book(self, automator, get_ws_url, get_schemas, wrong_event):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_event
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", ChannelTypes.DETAIL_ORDER_BOOK))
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
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.DETAIL_ORDER_BOOK)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_event_data_detail_order_book(
            self, automator, get_ws_url, get_schemas, wrong_data_event
    ):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_data_event
                                    .replace("$UN", "")
                                    .replace("$CHANNEL_TYPE", ChannelTypes.DETAIL_ORDER_BOOK))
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
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.DETAIL_ORDER_BOOK)
        finally:
            await automator.ws.close()


class TestSubscribeDiffOrderBook:
    @pytest.mark.asyncio
    async def test_subscribe_bad_subscription_diff_order_book(
            self, automator, get_ws_url, get_schemas, bad_subscription
    ):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(
                bad_subscription
                .replace("$EVENT", EventName.SUBSCRIBE)
                .replace("$CHANNEL_TYPE", ChannelTypes.DIFF_ORDER_BOOK)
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
    async def test_subscribe_invalid_channel_diff_order_book(
            self, automator, get_ws_url, get_schemas, invalid_channel_diff_order_book
    ):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(invalid_channel_diff_order_book.replace("$EVENT", EventName.SUBSCRIBE))
            msg = await automator.ws.wait_for_data()
            Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
            BasicAssertions.check_equal(data["data"]["message"], DataMessage.INVALID_CHANNEL)
            BasicAssertions.check_equal(data["channel"], "")
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_channel_diff_order_book(self, automator, get_ws_url, get_schemas, wrong_channel):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_channel
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", ChannelTypes.DIFF_ORDER_BOOK))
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
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.DIFF_ORDER_BOOK)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_event_diff_order_book(self, automator, get_ws_url, get_schemas, wrong_event):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_event
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", ChannelTypes.DIFF_ORDER_BOOK))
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
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.DIFF_ORDER_BOOK)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_event_data_diff_order_book(
            self, automator, get_ws_url, get_schemas, wrong_data_event
    ):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_data_event
                                    .replace("$UN", "")
                                    .replace("$CHANNEL_TYPE", ChannelTypes.DIFF_ORDER_BOOK))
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
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.DIFF_ORDER_BOOK)
        finally:
            await automator.ws.close()


class TestSubscribeFundingRate:
    @pytest.mark.asyncio
    async def test_subscribe_bad_subscription_funding_rate(self, automator, get_ws_url, get_schemas, bad_subscription):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(
                bad_subscription
                .replace("$EVENT", EventName.SUBSCRIBE)
                .replace("$CHANNEL_TYPE", ChannelTypes.FUNDING_RATE)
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
    async def test_subscribe_invalid_channel_funding_rate(
            self, automator, get_ws_url, get_schemas, invalid_channel_funding_rate
    ):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(invalid_channel_funding_rate.replace("$EVENT", EventName.SUBSCRIBE))
            msg = await automator.ws.wait_for_data()
            Schema.validate_schema(msg, get_schemas["wrong_json_schema"])
            data = json.loads(msg)
            BasicAssertions.check_equal(data["event"], EventStatus.ERROR)
            BasicAssertions.check_equal(data["data"]["message"], DataMessage.INVALID_CHANNEL)
            BasicAssertions.check_equal(data["channel"], "")
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_channel_funding_rate(self, automator, get_ws_url, get_schemas, wrong_channel):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_channel
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", ChannelTypes.FUNDING_RATE))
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
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.FUNDING_RATE)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_event_funding_rate(self, automator, get_ws_url, get_schemas, wrong_event):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_event
                                    .replace("$EVENT", EventName.SUBSCRIBE)
                                    .replace("$CHANNEL_TYPE", ChannelTypes.FUNDING_RATE))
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
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.FUNDING_RATE)
        finally:
            await automator.ws.close()

    @pytest.mark.asyncio
    async def test_subscribe_incorrect_event_data_funding_rate(
            self, automator, get_ws_url, get_schemas, wrong_data_event
    ):
        await automator.ws.connect(get_ws_url)
        try:
            await automator.ws.send(wrong_data_event
                                    .replace("$UN", "")
                                    .replace("$CHANNEL_TYPE", ChannelTypes.FUNDING_RATE))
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
            BasicAssertions.check_sub_in_full(data["channel"], ChannelTypes.FUNDING_RATE)
        finally:
            await automator.ws.close()
