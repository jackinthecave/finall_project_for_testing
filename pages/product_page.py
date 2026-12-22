"""Product detail page object."""
from pages.base_page import BasePage


class ProductPage(BasePage):
    NAME = BasePage.data_test("product-name")
    PRICE = BasePage.data_test("unit-price")
    OFFER_PRICE = BasePage.data_test("offer-price")
    DESCRIPTION = BasePage.data_test("product-description")
    QUANTITY = BasePage.data_test("quantity")
    INCREASE = BasePage.data_test("increase-quantity")
    DECREASE = BasePage.data_test("decrease-quantity")
    ADD_TO_CART = BasePage.data_test("add-to-cart")
    ADD_TO_FAVORITES = BasePage.data_test("add-to-favorites")

    def name(self):
        return self.text(self.NAME)

    def price(self):
        if self.is_visible(self.OFFER_PRICE, timeout=3):
            return self.text(self.OFFER_PRICE)
        return self.text(self.PRICE)

    def description(self):
        return self.text(self.DESCRIPTION)

    def set_quantity(self, quantity: int):
        self.type(self.QUANTITY, str(quantity))
        return self

    def add_to_cart(self, quantity=None):
        if quantity is not None:
            self.set_quantity(quantity)
        self.click(self.ADD_TO_CART)
        return self

    def displayed_name(self):
        return self.visible(self.NAME).text.strip()
