"""Test FoundIt authentication using the Page Object Model
to separate browser interactions from test logic and assertions.
"""

import pytest

from pages.home_page import HomePage
from pages.login_page import LoginPage


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.authentication
def test_valid_login(driver, base_url, admin_username, admin_password):
    """Verify successful administrator login using valid credentials.

    Use LoginPage to perform authentication and HomePage to retrieve
    the catalog navigation text for verification.
    """

    driver.get(base_url)
    login_page = LoginPage(driver)
    login_page.log_in(admin_username, admin_password)
    home_page = HomePage(driver)

    assert home_page.get_catalog_text() == "Catalog"


@pytest.mark.regression
@pytest.mark.authentication
@pytest.mark.parametrize(
    "password,expected_error",
    [
        ("wrong_password", "Invalid credentials"),
        ("123456", "Invalid credentials"),
        ("WrongPassword!", "Invalid credentials"),
    ],
    ids=["incorrect_password", "numeric_password", "mixed_character_password"],
)
def test_invalid_password(driver, base_url, admin_username, password, expected_error):
    """Verify that an administrator cannot log in with an incorrect
    password and that the application displays an appropriate error.
    """

    driver.get(base_url)
    login_page = LoginPage(driver)
    login_page.log_in(admin_username, password)

    assert login_page.get_error_message() == expected_error
