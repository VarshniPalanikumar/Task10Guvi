from datetime import time

import pytest
from selenium import webdriver
from selenium.webdriver.common.keys import Keys

@pytest.fixture
def start_browser():
    driver=webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    return driver