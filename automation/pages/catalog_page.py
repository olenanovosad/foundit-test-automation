from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class CatalogPage(BasePage):
    """Represent the catalog page and provide reusable methods
    for searching, filtering and retrieving item information.
    """
      
    SEARCH_INPUT = (By.ID, "searchInput")
    ITEM_NAMES = (By.CSS_SELECTOR, "#catalogBody tr td:first-child:not([colspan])")
    NO_RESULTS = (By.CSS_SELECTOR, "#catalogBody td[colspan='6']")
    TABLE_ROW = (By.CSS_SELECTOR, "#catalogBody tr")
    CATEGORY_FILTER = (By.ID, "categoryFilter")
    CAMPUS_FILTER = (By.ID, "campusFilter")
    STATUS_FILTER = (By.ID, "statusFilter")
    ADD_ITEM = (By.CLASS_NAME, "catalog-add-btn")

    def search_items(self, search_text: str) -> None:
        """Enter a search term and wait for the table to refresh."""
        old_row = self.wait_for_visibility(self.TABLE_ROW)
        self.type_text(self.SEARCH_INPUT, search_text)
        self.wait.until(EC.staleness_of(old_row))

    def get_items_names(self) -> list[str]:
        """Retrieve item names from the catalog table so that tests
           can compare displayed results with expected test data.
        """
        elements = self.driver.find_elements(*self.ITEM_NAMES)
        names = []

        for element in elements:
           names.append(element.text)

        return names   

    def get_no_results_message(self) -> str:
       """Wait for the empty-results message and return its text."""
       return self.wait_for_visibility(self.NO_RESULTS).text

    def filter_by_category(self, category: str) -> None:
        """Filter catalog items by the selected category."""

        old_row = self.wait_for_visibility(self.TABLE_ROW)
        self.select_by_text(self.CATEGORY_FILTER, category)
        self.wait.until(EC.staleness_of(old_row))

    def open_add_item_form(self) -> None:
        """Navigate from the catalog to the Add Item form."""
        self.click(self.ADD_ITEM)

