from selenium.webdriver.common.by import By

from config.config import BASE_URL
from pages.base_page import BasePage


class LoginPage(BasePage):

    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "submit")
    SUCCESS_MESSAGE = (By.TAG_NAME, "h1")

    def open(self):
        self.driver.get(BASE_URL)

    def enter_username(self, username):
        self.type(self.USERNAME, username)

    def enter_password(self, password):
        self.type(self.PASSWORD, password)

    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_success_message(self):
        return self.get_text(self.SUCCESS_MESSAGE)