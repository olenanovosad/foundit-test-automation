"""Provide reusable fixtures and configuration for automated tests."""

import base64
import os
from pathlib import Path
from uuid import uuid4

import httpx
import pytest
import pytest_html
from dotenv import load_dotenv
from selenium import webdriver

from pages.catalog_page import CatalogPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils.database import delete_item_by_name

# Build an absolute path to the screenshots directory inside automation.
# Move up two directories from conftest.py to avoid hardcoding paths
# and allow the framework to run on different computers and operating systems.
SCREENSHOT_DIR = Path(__file__).resolve().parent.parent / "screenshots"

# Load local environment configuration for test execution.
load_dotenv()


@pytest.fixture
def driver():
    """Provide a Chrome browser session for each test."""
    # Configure Chrome settings before starting the browser.
    options = webdriver.ChromeOptions()

    # Enable headless mode when requested through an environment variable.
    if os.getenv("HEADLESS", "false").lower() == "true":
        options.add_argument("--headless")
        options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)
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


@pytest.fixture
def catalog_page(driver, base_url, admin_username, admin_password) -> CatalogPage:
    """Prepare an authenticated catalog page for each test."""
    driver.get(base_url)
    login_page = LoginPage(driver)
    login_page.log_in(admin_username, admin_password)

    home_page = HomePage(driver)
    home_page.open_catalog()

    catalog_page = CatalogPage(driver)

    return catalog_page


@pytest.fixture
def unique_item_name():
    """Generate a unique item name and remove matching test
    records after execution, even if an assertion fails.
    """
    item_name = f"Test Laptop {uuid4().hex[:8]}"
    yield item_name
    delete_item_by_name(item_name)


@pytest.fixture
def authenticated_client(base_url, admin_username, admin_password):
    """Provide an authenticated HTTP client and automatically
    close it after test execution or setup failure.
    """
    with httpx.Client(base_url=base_url, timeout=5) as client:
        data = {"username": admin_username, "password": admin_password}

        response = client.post("/api/auth/login", json=data)

        assert response.status_code == 200
        assert response.json()["success"] is True

        yield client


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    """Access the test execution report to identify failures
    and capture screenshots before the browser closes.
    """
    report = yield

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver is not None:
            SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

            # Generate a unique filename for the failed test.
            filename = f"{item.originalname or item.name}_{uuid4().hex[:8]}.png"

            # Capture the screenshot once as PNG bytes.
            screenshot = driver.get_screenshot_as_png()

            # Save a local copy.
            (SCREENSHOT_DIR / filename).write_bytes(screenshot)

            # Encode the screenshot for embedding in the HTML report.
            encoded_image = base64.b64encode(screenshot).decode("ascii")

            # Attach the screenshot to the failed test report.
            extras = getattr(report, "extras", [])
            extras.append(pytest_html.extras.png(encoded_image))
            report.extras = extras

    return report
