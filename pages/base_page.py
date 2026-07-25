from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import config.config as app_config
from utils.logger import logger

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, app_config.config.EXPLICIT_WAIT)

    def click(self, locator):
        self.wait_until_clickable(locator).click()

    def type(self, locator, text):
        element = self.wait_until_visible(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        return self.wait_until_visible(locator).text

    def is_visible(self, locator):
        try:
            return self.wait_until_visible(locator).is_displayed()
        except TimeoutException:
            return False
        
    def wait_until_visible(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )
    
    def wait_until_clickable(self, locator):
        return self.wait.until(
            EC.element_to_be_clickable(locator)
        )
    
    def get_attribute(self, locator, attribute):
        return self.wait_until_visible(locator).get_attribute(attribute)