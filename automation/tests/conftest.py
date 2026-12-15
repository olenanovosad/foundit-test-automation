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
