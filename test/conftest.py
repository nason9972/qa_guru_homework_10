import pytest
from selene import browser
from selenium import webdriver


@pytest.fixture(scope="function")
def config_browser():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-extensions")
    browser.config.driver_options = options
    browser.config.base_url = "https://demoqa.com"
    browser.config.timeout = 2

    yield

    browser.quit()
