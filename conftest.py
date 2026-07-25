import os
import pytest
from datetime import datetime
from utils.browserManager import BrowserManager

def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="edge"
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
    )

@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    driver = BrowserManager.get_driver(browser, headless)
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