from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class CatalogPage(BasePage):
    """Represent the catalog page and provide reusable methods
    for searching, filtering and retrieving item information.
    """
      
    SEARCH_INPUT = (By.ID, "searchInput")
    ITEM_NAMES = (By.CSS_SELECTOR,"#catalogBody tr td:first-child")

    def search_items(self, search_text: str) -> None:
        """Enter a search term to filter the catalog results."""
        self.type_text(self.SEARCH_INPUT,search_text)
