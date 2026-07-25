class Settings:
    def __init__(
        self,
        base_url,
        browser,
        headless,
        implicit_wait,
        explicit_wait
    ):
        self.BASE_URL = base_url
        self.BROWSER = browser
        self.HEADLESS = headless
        self.IMPLICIT_WAIT = implicit_wait
        self.EXPLICIT_WAIT = explicit_wait