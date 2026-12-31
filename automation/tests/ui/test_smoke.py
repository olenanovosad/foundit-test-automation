"""Verify that critical homepage functionality is available."""

import pytest

from pages.home_page import HomePage


@pytest.mark.smoke
@pytest.mark.regression
def test_home_page_loads(driver, base_url):
    """Verify the homepage title and successful loading of
    recent lost and found items.
    """
    driver.get(base_url)
    home_page = HomePage(driver)

    assert driver.title == "BCIT lost and found | Home"

    home_page.wait_for_recent_items()
