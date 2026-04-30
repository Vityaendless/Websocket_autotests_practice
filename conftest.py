import pytest
import random
import pytest_asyncio

from auxiliary.urls import BaseUrls
from auxiliary.automator import Automator
from auxiliary.helpers.schemas import schemas
from auxiliary.helpers.data.markets import MARKETS
from auxiliary.helpers.data.wrong_jsons import (INVALID_JSONS, INVALID_HB_JSONS, BAD_SUBSCRIPTION, BAD_SUBSCRIPTION_HB,
                                                INVALID_CHANNEL_OB, INVALID_CHANNEL_LT, INVALID_CHANNEL_LO,
                                                INVALID_CHANNEL_DOB, INVALID_CHANNEL_DiffOB, INVALID_CHANNEL_FR,
                                                WRONG_CHANNELS, WRONG_EVENTS, WRONG_DATA_EVENTS)
from auxiliary.helpers.constants.channel_info import TYPES_OF_CHANNELS


@pytest.fixture(scope="function")
def automator():
    a = Automator()
    yield a


@pytest.fixture(scope="function")
def get_ws_url():
    yield BaseUrls.WS_URL


@pytest_asyncio.fixture
async def ws_connection(automator, get_ws_url):
    await automator.ws.connect(get_ws_url)
    yield automator.ws
    await automator.ws.close()


@pytest.fixture(params=TYPES_OF_CHANNELS)
def channel_type(request):
    return request.param


@pytest.fixture(scope="function")
def get_schemas():
    yield schemas


@pytest.fixture(scope="session", params=random.sample(MARKETS, 5))
def market(request):
    yield request.param


@pytest.fixture(scope="session", params=INVALID_JSONS)
def invalid_json(request):
    yield request.param


@pytest.fixture(scope="session", params=INVALID_HB_JSONS)
def invalid_hb_json(request):
    yield request.param


@pytest.fixture(scope="session", params=BAD_SUBSCRIPTION)
def bad_subscription(request):
    yield request.param


@pytest.fixture(scope="session", params=BAD_SUBSCRIPTION_HB)
def bad_subscription_hb(request):
    yield request.param



@pytest.fixture(scope="session", params=INVALID_CHANNEL_OB)
def invalid_channel_order_book(request):
    yield request.param


@pytest.fixture(scope="session", params=INVALID_CHANNEL_LT)
def invalid_channel_live_trades(request):
    yield request.param


@pytest.fixture(scope="session", params=INVALID_CHANNEL_LO)
def invalid_channel_live_orders(request):
    yield request.param


@pytest.fixture(scope="session", params=INVALID_CHANNEL_DOB)
def invalid_channel_detail_order_book(request):
    yield request.param


@pytest.fixture(scope="session", params=INVALID_CHANNEL_DiffOB)
def invalid_channel_diff_order_book(request):
    yield request.param


@pytest.fixture(scope="session", params=INVALID_CHANNEL_FR)
def invalid_channel_funding_rate(request):
    yield request.param


@pytest.fixture(scope="session", params=WRONG_CHANNELS)
def wrong_channel(request):
    yield request.param


@pytest.fixture(scope="session", params=WRONG_EVENTS)
def wrong_event(request):
    yield request.param


@pytest.fixture(scope="session", params=WRONG_DATA_EVENTS)
def wrong_data_event(request):
    yield request.param
