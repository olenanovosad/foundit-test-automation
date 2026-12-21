"""Centralize common Selenium operations to avoid duplicating
browser interactions and explicit waits across page objects.
"""
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

class BasePage:
 """Provide reusable browser methods that other page classes inherit."""

 def __init__ (self, driver, timeout=10):
    """Store the WebDriver instance and initialize a reusable
       explicit wait with a configurable timeout.
    """
    self.driver = driver
    self.wait = WebDriverWait(driver,timeout)

 def wait_for_visibility(self, locator):
    """Wait until an element becomes visible and return it,
       allowing page classes to reuse the same synchronization logic.
    """
    return self.wait.until(EC.visibility_of_element_located(locator))

 def click (self, locator:tuple[str,str]) -> WebElement:
   """Wait until an element is clickable before clicking it
      to reduce test failures caused by synchronization issues.
   """
   self.wait.until(EC.element_to_be_clickable(locator)).click()

 def type_text(self, locator: tuple[str,str], text):
   """Wait for an input field to become visible, clear its existing
      content and enter the provided text to ensure consistent input.
   """
   element = self.wait_for_visibility(locator)
   element.clear()
   element.send_keys(text)

 def wait_for_text(self, locator: tuple[str, str]) -> str:
    """Wait until an element contains text and return that text."""
    return self.wait.until(
        lambda driver: driver.find_element(*locator).text
    )  
 def select_by_text(self, locator, text: str) -> None:
    """Select a dropdown option by its visible text."""
    element = self.wait_for_visibility(locator)
    select = Select(element)
    select.select_by_visible_text(text)

 




     
    
   
   
   