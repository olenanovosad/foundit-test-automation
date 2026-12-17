"""Store homepage locators and reusable methods for interacting
   with FoundIt's homepage and verifying authentication outcomes.
"""

from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class HomePage(BasePage):
    """Represent the homepage using the Page Object Model pattern.

        Inherit common Selenium operations from BasePage to avoid
        duplicating browser interactions and synchronization logic.
    """

    CATALOG_NAV_ITEM = (By.ID,"navCatalogItem")

    def get_catalog_text(self)->str:
        """Wait for the administrator catalog navigation to appear
           and return its text for verification in the login test.
        """
        element = self.wait_for_visibility(self.CATALOG_NAV_ITEM)
        return element.text

    def open_catalog(self) -> None:
        """Navigate to the items catalog after authentication."""
        self.click(self.CATALOG_NAV_ITEM)
