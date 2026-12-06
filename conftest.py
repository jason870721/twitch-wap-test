import pytest
from selenium import webdriver

MOBILE_DEVICE = "Pixel 7"


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    # Chrome mobile emulation, so Twitch serves the mobile (WAP) site.
    options.add_experimental_option("mobileEmulation", {"deviceName": MOBILE_DEVICE})
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    # English UI, so text-based locators work on any machine.
    options.add_argument("--lang=en-US")
    options.add_experimental_option("prefs", {"intl.accept_languages": "en-US,en"})

    driver = webdriver.Chrome(options=options)
    # Make the window phone-sized so the whole emulated screen is visible.
    driver.set_window_rect(x=0, y=0, width=420, height=960)
    yield driver
    driver.quit()
