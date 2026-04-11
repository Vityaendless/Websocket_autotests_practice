import pytest

from auxiliary.urls import BaseUrls
from auxiliary.automator import Automator


@pytest.fixture(scope="function")
def automator():
    a = Automator()
    yield a

@pytest.fixture(scope="function")
def get_ws_url():
    yield BaseUrls.WS_URL
