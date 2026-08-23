import time

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


BASE_URL = "https://www.itlearn360.com/"
USERNAME = "demo@example.com"
PASSWORD = "Test123456$"


@pytest.fixture(scope="module")
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.set_page_load_timeout(60)

    yield browser

    browser.quit()


@pytest.mark.order(1)
def test_valid_login(driver):
    wait = WebDriverWait(driver, 30)

    # Open the ITLearn360 website
    driver.get(BASE_URL)

    # Click the Login link
    login_link = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//a[normalize-space()='Login']",
            )
        )
    )

    login_link.click()

    # Wait until the login page opens
    wait.until(
        EC.url_contains("/login")
    )

    # Locate the username/email field
    username_field = wait.until(
        EC.visibility_of_element_located(
            (
                By.CSS_SELECTOR,
                'input[type="email"], '
                'input[name="email"], '
                'input[name="username"], '
                'input[id*="email"], '
                'input[id*="user"]',
            )
        )
    )

    # Locate the password field
    password_field = wait.until(
        EC.visibility_of_element_located(
            (
                By.CSS_SELECTOR,
                'input[type="password"]',
            )
        )
    )

    # Enter login credentials
    username_field.clear()
    username_field.send_keys(USERNAME)

    password_field.clear()
    password_field.send_keys(PASSWORD)

    # Click the Login or Sign In button
    submit_button = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//button[@type='submit' and "
                "(contains(normalize-space(), 'Login') "
                "or contains(normalize-space(), 'Sign in'))]"
                " | //input[@type='submit']",
            )
        )
    )

    submit_button.click()
    # Wait until the user leaves the login page
    wait.until(
        lambda browser: (
            "/login" not in browser.current_url.lower()
        )
    )

    # Confirm that the Dashboard link appears
    dashboard_link = wait.until(
        EC.visibility_of_element_located(
            (
                By.XPATH,
                "//a[contains(normalize-space(), 'Dashboard')]",
            )
        )
    )

    assert dashboard_link.is_displayed(), (
        "\nValid login failed because the Dashboard link is not visible."
        f"\nCurrent URL: {driver.current_url}"
    )


@pytest.mark.order(2)
def test_dashboard_text(driver):
    wait = WebDriverWait(driver, 30)

    # Locate the Dashboard link
    dashboard_element = wait.until(
        EC.visibility_of_element_located(
            (
                By.XPATH,
                "//a[contains(normalize-space(), 'Dashboard')]",
            )
        )
    )

    expected_text = "Dashboard"
    actual_text = dashboard_element.text.strip()

    assert expected_text in actual_text, (
        "\nDashboard text verification failed."
        f"\nExpected text: {expected_text}"
        f"\nActual text:   {actual_text}"
    )