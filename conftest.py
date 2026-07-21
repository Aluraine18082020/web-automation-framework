import pytest

from utils.browserManager import BrowserManager


def pytest_addoption(parser):

    parser.addoption(

        "--browser",

        action="store",

        default="edge"

    )


@pytest.fixture
def driver(request):

    browser = request.config.getoption("--browser")

    driver = BrowserManager.get_driver(browser)

    yield driver

    driver.quit()