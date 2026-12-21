import pytest
from pages.add_item_page import AddItemPage
from utils.database import get_item_by_name

@pytest.mark.regression
def test_add_item(driver, catalog_page, unique_item_name):
    """Verify that an administrator can create an item
    and find it in the catalog.
    """
    catalog_page.open_add_item_form()
    add_item_page = AddItemPage(driver)
    add_item_page.add_item(unique_item_name,"Misc","Burnaby","Found")
    catalog_page.search_items(unique_item_name)
    item_names = catalog_page.get_items_names()


    assert item_names == [unique_item_name]

    record = get_item_by_name(unique_item_name)
    
    assert record == (unique_item_name,"Misc","Burnaby","found")


