from config.settings import Settings

config = Settings(
    base_url="https://google.com/",
    browser="edge",
    headless=False,
    implicit_wait=5,
    explicit_wait=10
)