import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Fixture for driver setup and teardown
@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

# Parameterized test for multiple login credentials
@pytest.mark.parametrize("username,password,expected_text", [
    ("Demo12", "Test123456$", "Dashboard"),
    ("demo1234", "Test1234", "Dashboard"),  # Example second set
])
def test_login_with_multiple_credentials(driver, username, password, expected_text):
    driver.get("https://demo.itlearn360.com/")
    time.sleep(1)

    # Click login button
    driver.find_element(By.LINK_TEXT, "Log in").click()
    time.sleep(1)

    # Enter credentials
    driver.find_element(By.ID, "user_login").send_keys(username)
    driver.find_element(By.ID, "user_pass").send_keys(password)

    # Submit form
    driver.find_element(By.ID, "wp-submit").click()

