"""Checkout wizard page object.

Steps: cart -> sign in -> address -> payment -> confirmation.
"""
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    # step 2 - sign in
    PROCEED_2 = BasePage.data_test("proceed-2")
    PROCEED_2_GUEST = BasePage.data_test("proceed-2-guest")
    EMAIL = BasePage.data_test("email")
    PASSWORD = BasePage.data_test("password")
    LOGIN_SUBMIT = BasePage.data_test("login-submit")

    # step 3 - address
    COUNTRY = BasePage.data_test("country")
    POSTAL_CODE = BasePage.data_test("postal_code")
    HOUSE_NUMBER = BasePage.data_test("house_number")
    STREET = BasePage.data_test("street")
    CITY = BasePage.data_test("city")
    STATE = BasePage.data_test("state")
    PROCEED_3 = BasePage.data_test("proceed-3")

    # step 4 - payment
    PAYMENT_METHOD = BasePage.data_test("payment-method")
    FINISH = BasePage.data_test("finish")
    PAYMENT_ERROR = BasePage.data_test("payment-error-message")
    SUCCESS = BasePage.data_test("payment-success-message")

    CHECKOUT_PATH = "/checkout"

    def open(self):
        return super().open(self.CHECKOUT_PATH)

    def proceed_from_sign_in(self):
        """Continue as the already logged-in customer."""
        if self.is_visible(self.PROCEED_2, timeout=5):
            self.click(self.PROCEED_2)
        else:
            # Fallback: the login form is still visible in the wizard.
            self.click(self.PROCEED_2_GUEST)
        return self

    def fill_address(self, address: dict):
        """Only fill fields that are empty - a logged-in user has them prefilled."""
        fields = {
            "country": self.COUNTRY,
            "postal_code": self.POSTAL_CODE,
            "house_number": self.HOUSE_NUMBER,
            "street": self.STREET,
            "city": self.CITY,
            "state": self.STATE,
        }
        for key, locator in fields.items():
            if key not in address:
                continue
            value = address[key]
            element = self.visible(locator)
            if not (element.get_attribute("value") or "").strip():
                if key == "country":
                    self.select_by_value(locator, str(value))
                else:
                    self.type(locator, str(value))
        return self

    def proceed_from_address(self):
        self.click(self.PROCEED_3)
        return self

    def pay(self, method="cash-on-delivery"):
        self.select_by_value(self.PAYMENT_METHOD, method)
        self.click(self.FINISH)
        return self

    def success_message(self):
        return self.text(self.SUCCESS)

    def payment_error(self):
        return self.text(self.PAYMENT_ERROR)
