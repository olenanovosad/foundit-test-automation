"""Store homepage locators and reusable methods for interacting
with FoundIt's homepage and verifying authentication outcomes.
"""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage(BasePage):
    """Represent the homepage using the Page Object Model pattern.

    Inherit common Selenium operations from BasePage to avoid
    duplicating browser interactions and synchronization logic.
    """

    CATALOG_NAV_ITEM = (By.ID, "navCatalogItem")
    LOST_ITEMS = (By.CSS_SELECTOR, "#lostItemsBody tr td:first-child:not([colspan])")
    FOUND_ITEMS = (By.CSS_SELECTOR, "#foundItemsBody tr td:first-child:not([colspan])")

    def get_catalog_text(self) -> str:
        """Wait for the administrator catalog navigation to appear
        and return its text for verification in the login test.
        """
        element = self.wait_for_visibility(self.CATALOG_NAV_ITEM)
        return element.text

    def open_catalog(self) -> None:
        """Navigate to the items catalog after authentication."""
        self.click(self.CATALOG_NAV_ITEM)

    def wait_for_recent_items(self) -> None:
        """Wait until both Lost and Found tables display actual item records."""
        self.wait_for_visibility(self.LOST_ITEMS)
        self.wait_for_visibility(self.FOUND_ITEMS)
