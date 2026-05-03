import pytest
import random
import pytest_asyncio

from auxiliary.urls import BaseUrls
from auxiliary.automator import Automator
from auxiliary.helpers.schemas import common_schemas
from auxiliary.helpers.data.markets import MARKETS
from auxiliary.helpers.data.wrong_jsons import (INVALID_JSONS, INVALID_HB_JSONS, BAD_SUBSCRIPTION, BAD_SUBSCRIPTION_HB,
                                                INVALID_CHANNEL, WRONG_CHANNELS, WRONG_EVENTS, WRONG_DATA_EVENTS,
                                                ERROR_MSGS, ERROR_DATA)
from auxiliary.helpers.constants.channel_info import TYPES_OF_CHANNELS
from auxiliary.helpers.help_functions import ModifyElements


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


@pytest.fixture(scope="session")
def random_channel_type():
    return ModifyElements.get_random_elements(TYPES_OF_CHANNELS)


@pytest.fixture(scope="session")
def random_diff_channel_type(random_channel_type):
    return ModifyElements.get_random_different(TYPES_OF_CHANNELS, random_channel_type)


@pytest.fixture(scope="function")
def get_schemas():
    yield common_schemas


@pytest.fixture(scope="session", params=random.sample(MARKETS, 5))
def market(request):
    yield request.param


@pytest.fixture(scope="session")
def random_market():
    return ModifyElements.get_random_elements(MARKETS)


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


@pytest.fixture(scope="session", params=INVALID_CHANNEL)
def invalid_channel(request):
    yield request.param


@pytest.fixture(scope="session")
def random_err_msg():
    return ModifyElements.get_random_elements(list(ERROR_MSGS.values()))


@pytest.fixture(scope="session", params=WRONG_CHANNELS)
def wrong_channel(request):
    yield request.param


@pytest.fixture(scope="session", params=WRONG_EVENTS)
def wrong_event(request):
    yield request.param


@pytest.fixture(scope="session", params=WRONG_DATA_EVENTS)
def wrong_data_event(request):
    yield request.param


@pytest.fixture(scope="session")
def random_err_data():
    return ModifyElements.get_random_elements(list(ERROR_DATA.values()))
