"""Verify catalog search and category filtering functionality
using predefined database records and parameterized test data.
"""

import pytest

pytestmark = [pytest.mark.regression, pytest.mark.catalog]


@pytest.mark.parametrize(
    "search_input, expected_results",
    [
        ("Black Laptop", ["Black Laptop"]),
        ("Laptop", ["Laptop Charger", "Black Laptop"]),
        ("laptop", ["Laptop Charger", "Black Laptop"]),
        ("LAPTOP", ["Laptop Charger", "Black Laptop"]),
    ],
)
def test_search_by_name(catalog_page, search_input, expected_results):
    """Verify full-name, partial and case-insensitive catalog searches."""
    catalog_page.search_items(search_input)

    item_names = catalog_page.get_items_names()

    assert sorted(item_names) == sorted(expected_results)


def test_search_no_results(catalog_page):
    """Verify that a non-matching search returns no items
    and displays an appropriate message.
    """
    catalog_page.search_items("not exist2")

    search_results = catalog_page.get_items_names()

    assert len(search_results) == 0
    assert catalog_page.get_no_results_message() == "No items found."


@pytest.mark.parametrize(
    "category, expected_items",
    [
        ("Electronics", ["Black Laptop", "Laptop Charger"]),
        ("Clothing", ["Blue Jacket"]),
        ("Keys & ID", ["Silver Keys"]),
        ("Bottles & containers", ["Water Bottle"]),
    ],
)
def test_filter_by_category(catalog_page, category, expected_items):
    """Verify that category filtering displays only matching items."""

    catalog_page.filter_by_category(category)
    item_names = catalog_page.get_items_names()

    assert sorted(item_names) == sorted(expected_items)
