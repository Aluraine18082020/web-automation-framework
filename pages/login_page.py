from selenium.webdriver.common.by import By
import config.config as app_config
from pages.base_page import BasePage
from utils.logger import logger
import allure

class LoginPage(BasePage):
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "submit")
    SUCCESS_MESSAGE = (By.TAG_NAME, "h1")
    ERROR_MESSAGE = (By.ID, "error")

    @allure.step("Open Login Page")
    def open(self):
        logger.info ("Open Login Page")
        print(app_config.config.BASE_URL)
        self.driver.get(app_config.config.BASE_URL)

    @allure.step("Enter Username")
    def enter_username(self, username):
        logger.info ("Enter username")
        self.type(self.USERNAME, username)

    @allure.step("Enter Password")
    def enter_password(self, password):
        logger.info ("Enter password")
        self.type(self.PASSWORD, password)

    def click_login(self):
        logger.info ("Click Login Button")
        self.click(self.LOGIN_BUTTON)

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_success_message(self):
        return self.get_text(self.SUCCESS_MESSAGE)
    
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)
    
    def verify_login_success(self, expected_message):
        logger.info ("Verify login success")
        actual = self.get_success_message()
        assert actual == expected_message

    def verify_login_failed(self, expected_message):
        logger.info ("Verify login failed")
        actual = self.get_error_message()
        assert actual == expected_message