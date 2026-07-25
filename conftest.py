import os
from datetime import datetime

import pytest

from config.config import init_config
import config.config as app_config
from utils.browserManager import BrowserManager


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="edge",
        help="Browser to execute tests"
    )

    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run browser in headless mode"
    )

    parser.addoption(
        "--env",
        action="store",
        default="dev",
        help="Target environment"
    )


@pytest.fixture(scope="session", autouse=True)
def init_environment(request):
    env = request.config.getoption("--env")

    init_config(env)

    app_config.config.BROWSER = request.config.getoption("--browser")
    app_config.config.HEADLESS = request.config.getoption("--headless")


@pytest.fixture
def driver():
    driver = BrowserManager.get_driver()

    yield driver

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")

        if driver:
            os.makedirs("reports/screenshots", exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"reports/screenshots/{item.name}_{timestamp}.png"

            driver.save_screenshot(filename)

            print(f"\n📸 Screenshot saved: {filename}")