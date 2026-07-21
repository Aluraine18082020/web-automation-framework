from config.config import BASE_URL


def test_open(driver):

    driver.get(BASE_URL)

    assert "Test Login" in driver.title