import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope="function")
def browser():
    options = Options()
    driver = webdriver.Edge()
    driver.maximize_window()
    driver.implicitly_wait(5)
    yield driver
    driver.quit()