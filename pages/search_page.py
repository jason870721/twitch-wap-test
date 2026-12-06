from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage
from pages.streamer_page import StreamerPage


class SearchPage(BasePage):
    SEARCH_INPUT = (By.CSS_SELECTOR, 'input[type="search"]')
    STREAMER_CARD = (By.CSS_SELECTOR, "button:has(h4)")

    def search(self, text):
        self.click(self.SEARCH_INPUT)
        field = self.find(self.SEARCH_INPUT)
        field.send_keys(text, Keys.ENTER)
        self.find(self.STREAMER_CARD)  # wait for the results
        return self

    def select_streamer(self):
        """Open the first streamer card."""
        card = self.find(self.STREAMER_CARD)
        name = card.find_element(By.TAG_NAME, "h4").text
        self.click(self.STREAMER_CARD)
        return StreamerPage(self.driver, name)
