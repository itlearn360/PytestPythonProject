import time

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


@pytest.fixture(scope="module")
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    # driver.quit()

@pytest.mark.order(1)
def test_alid_login(driver):
    driver.get("https://demo.itlearn360.com/")
    driver.implicitly_wait(10)
    driver.find_element(By.LINK_TEXT, "Log in").click()
    time.sleep(5)
    driver.find_element(By.ID, "user_login").send_keys("Demo12")
    driver.find_element(By.ID, "user_pass").send_keys("Test123456$")
    driver.find_element(By.ID, "wp-submit").click()

@pytest.mark.order(2)
def test_dashboard_text(driver):
    expected_text="Dashboard"
    actual_text=driver.find_element(By.CLASS_NAME, "lg_button").text
    assert actual_text == expected_text
