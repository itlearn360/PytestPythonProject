import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_valid_login(driver):
    driver.get("https://demo.itlearn360.com/")
    driver.implicitly_wait(10)
    driver.find_element(By.LINK_TEXT, "Log in").click()
    time.sleep(1)
    driver.find_element(By.ID, "user_login").send_keys("Demo12")
    driver.find_element(By.ID, "user_pass").send_keys("Test123456$")
    driver.find_element(By.ID, "wp-submit").click()

    # assert "dashboard" in driver.page_source.lower()