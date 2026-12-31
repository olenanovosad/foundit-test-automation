from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class AddItemPage(BasePage):
    """Represent the Add Item page and provide reusable methods
    for entering item details and submitting the form.
    """

    ITEM_NAME = (By.ID, "item_name")
    CATEGORY = (By.ID, "category")
    CAMPUS = (By.ID, "campus")
    STATUS = (By.ID, "status")
    SAVE_BTN = (By.CLASS_NAME, "save-btn")

    def add_item(self, item_name: str, category: str, campus: str, status: str) -> None:
        """Complete mandatory fields and submit the Add Item form."""
        self.type_text(self.ITEM_NAME, item_name)
        self.select_by_text(self.CATEGORY, category)
        self.select_by_text(self.CAMPUS, campus)
        self.select_by_text(self.STATUS, status)
        self.click(self.SAVE_BTN)
