"""Product listing, search, sort and detail page tests."""
import re

import pytest

from config import settings

DATA = settings.load_json("products.json")


def _money(text: str) -> float:
    match = re.search(r"\d[\d,]*\.?\d*", text.replace("$", ""))
    return float(match.group().replace(",", "")) if match else 0.0


@pytest.mark.smoke
@pytest.mark.p1
def test_product_list_loads(products_page):
    products_page.open()
    assert products_page.is_visible(products_page.PRODUCT_CARD)
    assert len(products_page.product_names()) >= 1


@pytest.mark.smoke
@pytest.mark.p2
@pytest.mark.parametrize(
    "case", DATA["search_terms"], ids=[case["query"] for case in DATA["search_terms"]]
)
def test_search_returns_matching_products(products_page, case):
    products_page.open()
    products_page.search(case["query"])
    names = products_page.product_names()
    assert names, "Search returned no products"
    assert all(case["expected"] in name.lower() for name in names)


@pytest.mark.regression
@pytest.mark.p2
@pytest.mark.parametrize(
    "option", DATA["sort_options"], ids=[option["label"] for option in DATA["sort_options"]]
)
def test_sort_products(products_page, option):
    products_page.open()
    products_page.sort_by(option["value"])
    names = products_page.product_names()
    assert len(names) >= 2

    if option["value"] == "name,asc":
        assert names == sorted(names, key=str.lower)
    else:
        values = [_money(price) for price in products_page.prices()]
        assert values == sorted(values, reverse=True)


@pytest.mark.smoke
@pytest.mark.p2
def test_product_details_show_name_and_price(products_page, product_page):
    products_page.open()
    products_page.search("hammer")
    products_page.open_product_by_name("hammer")
    assert product_page.name()
    assert product_page.price()
    assert product_page.description()


@pytest.mark.regression
@pytest.mark.p3
def test_search_reset_shows_all_products(products_page):
    products_page.open()
    products_page.search("hammer")
    filtered = len(products_page.product_names())
    products_page.reset_search()
    assert len(products_page.product_names()) >= filtered
