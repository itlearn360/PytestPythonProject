import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.mark.smoke
def test_homepage_title(driver):
    driver.get("https://demo.itlearn360.com/")
    assert driver.title == "Online Training – Courses & Certification | ITLearn360"

@pytest.mark.smoke
def test_login_button_visible(driver):
    driver.get("https://demo.itlearn360.com/")
    login_btn = driver.find_element(By.LINK_TEXT, "Log in")
    assert login_btn.is_displayed()

@pytest.mark.regression
def test_valid_login(driver):
    driver.get("https://demo.itlearn360.com/")
    driver.implicitly_wait(10)
    driver.find_element(By.LINK_TEXT, "Log in").click()
    time.sleep(1)
    driver.find_element(By.ID, "user_login").send_keys("Demo12")
    driver.find_element(By.ID, "user_pass").send_keys("Test123456$")
    driver.find_element(By.ID, "wp-submit").click()