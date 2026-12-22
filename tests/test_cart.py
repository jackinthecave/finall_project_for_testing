"""Cart tests: add, totals, quantity change and persistence."""
import pytest


@pytest.mark.smoke
@pytest.mark.p1
def test_add_to_cart_from_product_page(product_in_cart):
    titles = product_in_cart.product_titles()
    assert titles, "The added product is not visible in the cart"


@pytest.mark.smoke
@pytest.mark.p1
def test_cart_shows_total(product_in_cart):
    total = product_in_cart.total()
    assert "$" in total, f"Expected a money value, got: {total}"


@pytest.mark.regression
@pytest.mark.p2
def test_change_quantity_updates_total(product_in_cart):
    before = product_in_cart.total()
    product_in_cart.set_quantity(2, previous_total=before)
    after = product_in_cart.total()
    assert before != after, "Total did not change after quantity update"


@pytest.mark.regression
@pytest.mark.p2
def test_cart_persists_after_navigation(product_in_cart):
    titles = product_in_cart.product_titles()
    product_in_cart.click(product_in_cart.NAV_HOME)
    product_in_cart.open_from_header()
    assert product_in_cart.product_titles() == titles
