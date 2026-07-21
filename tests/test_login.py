from pages.login_page import LoginPage

def test_valid_login(driver):
    login = LoginPage(driver)
    login.open()
    login.login("student", "Password123")
    assert login.get_success_message() == "Logged In Successfully"