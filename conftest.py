import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from locators import AuthorizationPageLocators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions



@pytest.fixture #браузер
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window
    yield driver
    driver.quit()

