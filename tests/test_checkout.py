"""End-to-end purchase test and a checkout cross-check."""
import pytest

from config import settings

ADDRESS = settings.load_json("addresses.json")["delivery_address"]


@pytest.mark.regression
@pytest.mark.p1
def test_full_purchase_from_login_to_confirmation(product_in_cart, checkout_page):
    """Login -> add to cart -> sign in step -> address -> payment -> confirmation."""
    product_in_cart.proceed_to_sign_in()
    checkout_page.proceed_from_sign_in()
    checkout_page.fill_address(ADDRESS)
    checkout_page.proceed_from_address()
    checkout_page.pay("cash-on-delivery")

    message = checkout_page.success_message()
    assert message, "No confirmation message was shown after payment"


@pytest.mark.regression
@pytest.mark.p2
def test_checkout_reaches_address_step(product_in_cart, checkout_page):
    product_in_cart.proceed_to_sign_in()
    checkout_page.proceed_from_sign_in()
    assert checkout_page.is_visible(checkout_page.PROCEED_3)
