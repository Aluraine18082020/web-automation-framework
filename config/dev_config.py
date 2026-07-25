from config.settings import Settings

config = Settings(
    base_url="https://practicetestautomation.com/practice-test-login/",
    browser="edge",
    headless=False,
    implicit_wait=5,
    explicit_wait=10
)