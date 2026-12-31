import pytest

@pytest.mark.smoke
@pytest.mark.regression
def test_home_page_loads(driver,base_url):
 """Verify that the homepage loads with the expected title."""
 driver.get(base_url)
 title = driver.title
 expected = "BCIT lost and found | Home"

 assert expected == title


