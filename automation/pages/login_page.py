"""Page object for FoundIt authentication functionality. 
   Store login page locators and reusable methods to avoid
   duplicating Selenium interactions across multiple tests. """

from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class LoginPage(BasePage):
    """Represent the login page using the Page Object Model pattern."""

    LOGIN_NAVIGATION_BTN = (By.ID, "sessionNavBtn")
    USERNAME_FIELD = (By.ID, "username")
    PASSWORD_FIELD = (By.ID, "password")
    SIGNIN_BTN = (By.ID, "loginSubmitBtn")
    LOGIN_ERROR = (By.ID, "loginError")

    def open_login_form(self):
        """Locate and click the navigation button to display the login form."""
        self.click(self.LOGIN_NAVIGATION_BTN)

    def enter_username(self,username):
        """Accept a username as a parameter instead of hardcoding it,
           allowing the method to be reused with different test data.
        """
        self.type_text(self.USERNAME_FIELD,username)

    def enter_password(self,password):
        """Accept and enter a password, supporting both valid
           and invalid login scenarios.
        """

        self.type_text(self.PASSWORD_FIELD,password)
        
    def click_sign_in(self):
        """Locate and click the sign-in button to submit the login form."""

        self.click(self.SIGNIN_BTN)

    def log_in(self, username, password):
        """Combine individual login actions into a reusable workflow
           for both positive and negative authentication tests.
        """
        self.open_login_form()
        self.enter_username(username)
        self.enter_password(password)
        self.click_sign_in()

    def get_error_message(self)-> str:
        """Wait for the login error message to appear and return
           its text so the test can verify unsuccessful authentication.
            """
        element = self.wait_for_visibility(self.LOGIN_ERROR)

        return self.wait_for_text(self.LOGIN_ERROR)