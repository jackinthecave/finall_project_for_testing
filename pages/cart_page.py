"""Shopping cart = first step of the checkout wizard (route: /checkout).

In Toolshop v5 the cart link in the header points to /checkout.
"""
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage


class CartPage(BasePage):
    NAV_CART = BasePage.data_test("nav-cart")
    NAV_HOME = BasePage.data_test("nav-home")
    PRODUCT_TITLES = BasePage.data_test("product-title")
    PRODUCT_QUANTITY = BasePage.data_test("product-quantity")
    LINE_PRICE = BasePage.data_test("line-price")
    SUBTOTAL = BasePage.data_test("cart-subtotal")
    TOTAL = BasePage.data_test("cart-total")
    CONTINUE_SHOPPING = BasePage.data_test("continue-shopping")
    PROCEED = BasePage.data_test("proceed-1")

    CART_PATH = "/checkout"

    def open(self):
        return super().open(self.CART_PATH)

    def open_from_header(self):
        self.click(self.NAV_CART)
        return self

    def product_titles(self):
        return self.texts(self.PRODUCT_TITLES)

    def quantities(self):
        return [element.get_attribute("value") for element in self.all_visible(self.PRODUCT_QUANTITY)]

    def set_quantity(self, quantity: int, index: int = 0, previous_total=None):
        fields = self.all_visible(self.PRODUCT_QUANTITY)
        element = fields[index]
        self.log.info("TYPE product-quantity <- %s", quantity)
        element.clear()
        element.send_keys(str(quantity))
        element.send_keys(Keys.TAB)  # blur fires Angular's (change) event
        if previous_total is not None:
            self.wait_total_changed(previous_total)
        return self

    def wait_total_changed(self, previous_total, timeout=20):
        try:
            self._wait(timeout).until(lambda d: self.total() != previous_total)
        except TimeoutException:
            self.log.warning("Cart total did not change from %s", previous_total)

    def line_prices(self):
        return self.texts(self.LINE_PRICE)

    def total(self):
        return self.text(self.TOTAL)

    def subtotal(self):
        return self.text(self.SUBTOTAL)

    def proceed_to_sign_in(self):
        self.click(self.PROCEED)
        return self
