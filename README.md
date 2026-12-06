# Twitch WAP Automation

Automated test for the Twitch mobile web site (WAP), using **Python, Selenium and pytest**.
Chrome's mobile emulation (Pixel 7) makes Twitch serve the mobile site.

![Test running locally](docs/demo.gif)

## Test steps

1. Go to Twitch (`m.twitch.tv`)
2. Click the search icon
3. Input `StarCraft II`
4. Scroll down 2 times
5. Select one streamer
6. Wait until the streamer page is loaded and take a screenshot

## Project structure

```
├── pages/                    # Page Object Model
│   ├── base_page.py          # Shared helpers: wait, click, pop-ups, scroll, screenshot
│   ├── home_page.py
│   ├── search_page.py
│   └── streamer_page.py
├── tests/
│   └── test_twitch_search.py
├── docs/
│   └── demo.gif              # The test running locally
├── screenshots/
│   └── streamer_page.png     # Screenshot taken by the test
├── conftest.py               # Chrome driver with mobile emulation
├── pytest.ini
└── requirements.txt
```

## How to run

Requires Python 3 and Google Chrome.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```
