"""Page Object Model classes."""

from pages.base_page import BasePage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.products_page import ProductsPage

__all__ = [
    "BasePage",
    "LoginPage",
    "ProductsPage",
    "ProductPage",
    "CartPage",
    "CheckoutPage",
]
