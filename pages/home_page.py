from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.search_page import SearchPage

URL = "https://m.twitch.tv/"


class HomePage(BasePage):
    SEARCH_ICON = (By.CSS_SELECTOR, 'a[href="/directory"]:has(svg)')

    def open(self):
        self.driver.get(URL)
        return self

    def click_search_icon(self):
        self.click(self.SEARCH_ICON)
        return SearchPage(self.driver)
