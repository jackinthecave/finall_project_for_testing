"""Login page object (routes: /auth/login, header sign-in / sign-out)."""
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    SIGN_IN_LINK = BasePage.data_test("nav-sign-in")
    USER_MENU = BasePage.data_test("nav-menu")
    SIGN_OUT_LINK = BasePage.data_test("nav-sign-out")
    EMAIL = BasePage.data_test("email")
    # In v5 the password input lives inside the app-password-input component.
    PASSWORD = (
        By.CSS_SELECTOR,
        "app-password-input input, input#password, input[type='password']",
    )
    FORM = BasePage.data_test("login-form")
    SUBMIT = BasePage.data_test("login-submit")
    ERROR = BasePage.data_test("login-error")
    CART_LINK = BasePage.data_test("nav-cart")

    LOGIN_PATH = "/auth/login"

    def open(self):
        return super().open(self.LOGIN_PATH)

    def open_from_header(self):
        self.click(self.SIGN_IN_LINK)
        return self

    def login(self, email: str, password: str):
        self.visible(self.FORM)  # wait until Angular has rendered the form
        self.type(self.EMAIL, email)
        self.type(self.PASSWORD, password)
        self.click(self.SUBMIT)
        try:
            self.wait_url_contains("/account", 20)
        except TimeoutException:
            self.log.warning("No redirect to /account after login")
        return self

    def is_logged_in(self, timeout=10):
        # The sign-out link exists but is hidden inside the user dropdown.
        try:
            self.wait_url_contains("/account", timeout)
            self.find(self.SIGN_OUT_LINK, timeout)
            return True
        except TimeoutException:
            return False

    def error_text(self):
        return self.text(self.ERROR)

    def logout(self):
        self.click(self.USER_MENU)  # open the dropdown first
        self.click(self.SIGN_OUT_LINK)
        return self
