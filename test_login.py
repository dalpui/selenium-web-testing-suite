import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage


@pytest.mark.parametrize(
    "username,password,expected",
    [
        ("tomsmith", "SuperSecretPassword!", True),
        ("tomsmith", "WrongPassword", False),
        ("wronguser", "SuperSecretPassword!", False),
        ("", "", False)
    ],
    ids=[
        "valid_credentials",
        "invalid_password",
        "invalid_username",
        "empty_credentials"
    ]
)
def test_login(driver, username, password, expected):

    page = LoginPage(driver)
    page.open()
    page.login(username, password)

    expected_page = "/secure" if expected else "/login"

    wait = WebDriverWait(driver, 15)

    wait.until(
        EC.url_to_be(
            "https://the-internet.herokuapp.com" + expected_page
        )
    )

    if expected:
        wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "a[href='/logout']")
            )
        )
    else:
        wait.until(
            EC.visibility_of_element_located((By.ID, "username"))
        )

    assert driver.current_url.endswith(expected_page)
