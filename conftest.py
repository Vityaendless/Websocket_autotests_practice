import pytest

from auxiliary.urls import BaseUrls
from auxiliary.automator import Automator
from auxiliary.helpers.schemas import schemas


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
