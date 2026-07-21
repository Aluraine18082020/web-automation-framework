from selenium import webdriver
from config.config import BROWSER, HEADLESS, IMPLICIT_WAIT

class BrowserManager:
    @staticmethod
    def get_driver(browser):
        browser = BROWSER.lower()
        if browser == "edge":
            options = webdriver.EdgeOptions()
            driver = webdriver.Edge(options=options)
        elif browser == "chrome":
            options = webdriver.ChromeOptions()
            driver = webdriver.Chrome(options=options)
        elif browser == "firefox":
            options = webdriver.FirefoxOptions()
            driver = webdriver.Firefox(options=options)
        else:
            raise Exception(f"Browser '{browser}' is not supported.")
        driver.maximize_window()
        driver.implicitly_wait(IMPLICIT_WAIT)
        return driver