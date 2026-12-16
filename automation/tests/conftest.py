"""Provide reusable fixtures and configuration for automated tests."""

import pytest
from selenium import webdriver
import os

@pytest.fixture
def driver():
    """Provide a Chrome browser session for each test."""
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

@pytest.fixture
def base_url():
    """Return the configured application URL."""
    return os.getenv("BASE_URL", "http://localhost:5000")

@pytest.fixture
def admin_username() -> str:
    """Retrieve the test username from the environment
    to avoid storing credentials in the source code.
    """
    return os.environ["ADMIN_USERNAME"]

@pytest.fixture
def admin_password() -> str:
    """Retrieve the test password from the environment
    to keep credentials separate from test logic.
    """
    return os.environ["ADMIN_PASSWORD"]
