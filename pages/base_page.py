import time
from pathlib import Path

from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

SCREENSHOT_DIR = Path(__file__).resolve().parent.parent / "screenshots"

# Buttons that close the pop-ups Twitch shows on the mobile site.
POPUP_BUTTONS = [
    # Bottom sheets with a "Continue watching" button ("Get the Twitch app", "Log in to follow ...")
    (By.XPATH, '//*[@role="dialog"]//button[normalize-space(.)="Continue watching"]'),
    # "Open in App or Login Options" bottom sheet
    (By.XPATH, '//*[@role="dialog"]//button[normalize-space(.)="Keep using web"]'),
    # Mature content / content classification warning before the video
    (By.CSS_SELECTOR, 'button[data-a-target="content-classification-gate-overlay-start-watching-button"]'),
    (By.CSS_SELECTOR, 'button[data-a-target="player-overlay-mature-accept"]'),
]


class BasePage:
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator, retries=3):
        # Pop-ups can appear a moment after the page loads (e.g. the login
        # sheet on Android), so close them and retry if the click is blocked.
        for attempt in range(retries):
            self.close_popups()
            try:
                self.wait.until(EC.element_to_be_clickable(locator)).click()
                return
            except ElementClickInterceptedException:
                if attempt == retries - 1:
                    raise
                time.sleep(1)

    def close_popups(self):
        """Close any known pop-up that is currently on screen."""
        for locator in POPUP_BUTTONS:
            for button in self.driver.find_elements(*locator):
                if button.is_displayed():
                    button.click()
                    time.sleep(0.5)

    def scroll_down(self, times=1, keys_per_scroll=3):
        for _ in range(times):
            ActionChains(self.driver).send_keys(Keys.ARROW_DOWN * keys_per_scroll).perform()
            time.sleep(1)

    def take_screenshot(self, name):
        SCREENSHOT_DIR.mkdir(exist_ok=True)
        path = SCREENSHOT_DIR / f"{name}.png"
        self.driver.save_screenshot(str(path))
        return path
