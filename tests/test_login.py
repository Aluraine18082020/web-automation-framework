import pytest
import allure
from pages.login_page import LoginPage

@allure.feature("Login")
@allure.story("Positive & Negative Login")
@allure.title("Verify login with multiple credential combinations")
@allure.description("Verify login functionality using valid and invalid credentials.")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "username,password,expected_message",
    [
        ("student", "Password123", "Logged In Successfully"),
        ("student", "WrongPassword", "Your password is invalid!"),
        ("wronguser", "Password123", "Your username is invalid!"),
        ("", "Password123", "Your username is invalid!"),
        ("student", "", "Your password is invalid!"),
        ("", "", "Your username is invalid!"),
    ]
)
def test_login(driver, username, password, expected_message):
    login = LoginPage(driver)
    login.open()
    login.login(username, password)
    if expected_message == "Logged In Successfully":
        login.verify_login_success(expected_message)
    else:
        login.verify_login_failed(expected_message)

@allure.feature("Login")
@allure.story("Invalid Password")
def test_invalid_password(driver):
    login = LoginPage(driver)
    login.open()
    login.login(
        "student",
        "wrongPassword"
    )
    assert login.get_error_message() == "Your password is invalid!"

