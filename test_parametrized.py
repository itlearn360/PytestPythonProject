import os
import time

import pytest
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


BASE_URL = "https://www.itlearn360.com/"
LOGIN_URL = "https://www.itlearn360.com/login"

EXPECTED_TITLE = "ITlearn360 | Speed • Clarity • Practical | ITlearn360"

USERNAME = os.getenv(
    "ITLEARN360_USERNAME",
    "demo@example.com",
)

PASSWORD = os.getenv(
    "ITLEARN360_PASSWORD",
    "Test123456$",
)


@pytest.fixture(scope="function")
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.set_page_load_timeout(60)

    yield browser

    browser.quit()


@pytest.mark.smoke
def test_homepage_title(driver):
    driver.get(BASE_URL)

    WebDriverWait(driver, 15).until(
        lambda browser: browser.title.strip() != ""
    )

    time.sleep(3)

    assert driver.title == EXPECTED_TITLE, (
        "\nHomepage title verification failed."
        f"\nExpected: {EXPECTED_TITLE}"
        f"\nActual:   {driver.title}"
    )


@pytest.mark.smoke
def test_login_button_visible(driver):
    driver.get(BASE_URL)

    login_button = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(
            (
                By.XPATH,
                "//a[normalize-space()='Login']"
                " | //button[normalize-space()='Login']",
            )
        )
    )

    assert login_button.is_displayed(), (
        "Login button is not visible."
    )


@pytest.mark.parametrize(
    "username,password,should_login",
    [
        (
            USERNAME,
            PASSWORD,
            True,
        ),
        (
            "demo1234@example.com",
            "Test1234",
            False,
        ),
    ],
)
@pytest.mark.regression
def test_login_with_multiple_credentials(
    driver,
    username,
    password,
    should_login,
):
    driver.get(LOGIN_URL)

    wait = WebDriverWait(driver, 60)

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

    password_field = wait.until(
        EC.visibility_of_element_located(
            (
                By.CSS_SELECTOR,
                'input[type="password"]',
            )
        )
    )

    username_field.clear()
    username_field.send_keys(username)

    password_field.clear()
    password_field.send_keys(password)

    login_button = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//button[@type='submit']"
                "[contains(normalize-space(), 'Login') "
                "or contains(normalize-space(), 'Sign in')]"
                " | //input[@type='submit']",
            )
        )
    )

    login_button.click()

    if should_login:
        wait.until(
            lambda browser: (
                "/login" not in browser.current_url.lower()
                or len(
                    browser.find_elements(
                        By.XPATH,
                        "//*[normalize-space()='Logout' "
                        "or normalize-space()='Dashboard']",
                    )
                )
                > 0
            )
        )

        time.sleep(3)

        dashboard_or_logout = driver.find_elements(
            By.XPATH,
            "//*[normalize-space()='Logout' "
            "or normalize-space()='Dashboard']",
        )

        assert (
            "login" not in driver.current_url.lower()
            or len(dashboard_or_logout) > 0
        ), (
            "\nValid login failed."
            f"\nUsername: {username}"
            f"\nCurrent URL: {driver.current_url}"
        )

    else:
        try:
            WebDriverWait(driver, 10).until(
                lambda browser: (
                    len(
                        browser.find_elements(
                            By.CSS_SELECTOR,
                            "[role='alert'], "
                            ".error, "
                            ".login-error, "
                            "[class*='error']",
                        )
                    )
                    > 0
                    or len(
                        browser.find_elements(
                            By.XPATH,
                            "//*[normalize-space()='Logout' "
                            "or normalize-space()='Dashboard']",
                        )
                    )
                    > 0
                )
            )
        except TimeoutException:
            pass

        dashboard_or_logout = driver.find_elements(
            By.XPATH,
            "//*[normalize-space()='Logout' "
            "or normalize-space()='Dashboard']",
        )

        assert len(dashboard_or_logout) == 0, (
            "\nInvalid credentials unexpectedly logged in."
            f"\nUsername: {username}"
            f"\nCurrent URL: {driver.current_url}"
        )

        assert "login" in driver.current_url.lower(), (
            "\nInvalid login did not remain on the login page."
            f"\nUsername: {username}"
            f"\nCurrent URL: {driver.current_url}"
        )