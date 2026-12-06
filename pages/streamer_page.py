from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class StreamerPage(BasePage):
    # The player shows a "Pause" button once the stream is playing.
    PAUSE_BUTTON = (By.CSS_SELECTOR, 'button[aria-label^="Pause"]')

    def __init__(self, driver, name):
        super().__init__(driver)
        self.name = name

    def wait_until_loaded(self):
        """Wait for the streamer page, close pop-ups, then wait until the stream is playing."""
        self.wait.until(lambda d: self.name.lower() in d.find_element(By.TAG_NAME, "body").text.lower())
        # Keep closing pop-ups (e.g. mature content warning) until the video plays.
        WebDriverWait(self.driver, 30).until(
            lambda d: self.close_popups() or d.find_elements(*self.PAUSE_BUTTON)
        )
        return self
