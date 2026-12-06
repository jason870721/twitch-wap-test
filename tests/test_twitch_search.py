from pages.home_page import HomePage


def test_search_starcraft_and_open_streamer(driver):
    # 1. Go to Twitch
    home = HomePage(driver).open()

    # 2. Click the search icon
    search = home.click_search_icon()

    # 3. Input "StarCraft II"
    search.search("StarCraft II")

    # 4. Scroll down 2 times
    search.scroll_down(times=2)

    # 5. Select one streamer
    streamer = search.select_streamer()

    # 6. Wait until the page is loaded and take a screenshot
    streamer.wait_until_loaded()
    screenshot = streamer.take_screenshot("streamer_page")

    assert "m.twitch.tv" in driver.current_url
    assert screenshot.exists()
