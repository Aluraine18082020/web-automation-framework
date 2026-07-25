import config.config as app_config
from selenium import webdriver

class BrowserManager:
    @staticmethod
    def get_driver():
        browser = app_config.config.BROWSER.lower()

        if browser == "edge":
            options = webdriver.EdgeOptions()

            if app_config.config.HEADLESS:
                options.add_argument("--headless=new")
                options.add_argument("--window-size=1920,1080")

            driver = webdriver.Edge(options=options)
        else:
            raise Exception(f"Browser '{browser}' is not supported.")

        if not app_config.config.HEADLESS:
            driver.maximize_window()

        driver.implicitly_wait(app_config.config.IMPLICIT_WAIT)

        return driver