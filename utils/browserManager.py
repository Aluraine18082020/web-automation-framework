from selenium import webdriver


class BrowserManager:

    @staticmethod
    def get_driver(browser):

        browser = browser.lower()

        if browser == "edge":

            options = webdriver.EdgeOptions()
            options.add_argument("--start-maximized")

            driver = webdriver.Edge(options=options)

        else:
            raise Exception(f"Browser '{browser}' is not supported.")

        driver.implicitly_wait(5)

        return driver