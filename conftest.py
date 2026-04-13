import pytest
import random

from auxiliary.urls import BaseUrls
from auxiliary.automator import Automator
from auxiliary.helpers.schemas import schemas
from auxiliary.helpers.data.markets import MARKETS


@pytest.fixture(scope="function")
def automator():
    a = Automator()
    yield a

@pytest.fixture(scope="function")
def get_ws_url():
    yield BaseUrls.WS_URL

@pytest.fixture(scope="function")
def get_schemas():
    yield schemas


@pytest.fixture(scope="session", params=random.sample(MARKETS, 5))
def market(request):
    yield request.param
