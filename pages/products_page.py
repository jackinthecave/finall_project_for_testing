"""Product listing / category / search page object."""
import re

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductsPage(BasePage):
    SEARCH_INPUT = BasePage.data_test("search-query")
    SEARCH_SUBMIT = BasePage.data_test("search-submit")
    SEARCH_RESET = BasePage.data_test("search-reset")
    SORT = BasePage.data_test("sort")
    PRODUCT_NAMES = BasePage.data_test("product-name")
    PRODUCT_PRICES = BasePage.data_test("product-price")
    RESULT_COUNT = BasePage.data_test("search-result-count")
    NO_RESULTS = BasePage.data_test("no-results")
    PAGE_TITLE = BasePage.data_test("page-title")
    PRODUCT_CARD = By.CSS_SELECTOR, "a.card"

    def search(self, query: str):
        self.type(self.SEARCH_INPUT, query)
        self.click(self.SEARCH_SUBMIT)
        # The shop first renders old cards, then replaces them with matches.
        needle = query.lower()
        try:
            self._wait(20).until(
                lambda d: bool(d.find_elements(*self.PRODUCT_NAMES))
                and all(
                    needle in element.text.lower()
                    for element in d.find_elements(*self.PRODUCT_NAMES)
                )
            )
        except TimeoutException:
            self.log.warning("Search results for %r did not settle", query)
        return self

    def reset_search(self):
        self.click(self.SEARCH_RESET)
        return self

    def sort_by(self, value: str):
        self.select_by_value(self.SORT, value)
        # The site reloads the list asynchronously after the select changes.
        try:
            self._wait(20).until(lambda d: self._is_sorted(d, value))
        except TimeoutException:
            self.log.warning("Sorted results for %r did not settle", value)
        return self

    @staticmethod
    def _is_sorted(driver, value: str) -> bool:
        if value == "name,asc":
            names = [e.text.strip() for e in driver.find_elements(*ProductsPage.PRODUCT_NAMES)]
            return bool(names) and names == sorted(names, key=str.lower)
        if value == "price,desc":
            values = []
            for element in driver.find_elements(*ProductsPage.PRODUCT_PRICES):
                match = re.search(r"\d[\d,]*\.?\d*", element.text.replace("$", ""))
                if match:
                    values.append(float(match.group().replace(",", "")))
            return len(values) >= 2 and values == sorted(values, reverse=True)
        return True

    def product_names(self):
        return self.texts(self.PRODUCT_NAMES)

    def prices(self):
        return self.texts(self.PRODUCT_PRICES)

    def result_count_text(self):
        return self.text(self.RESULT_COUNT)

    def has_no_results(self):
        return self.is_visible(self.NO_RESULTS, timeout=5)

    def open_product_by_name(self, name: str):
        """Find the card containing `name` and open its detail page."""
        for card in self.all_visible(self.PRODUCT_CARD):
            try:
                title = card.find_element(*BasePage.data_test("product-name")).text
            except Exception:
                continue
            if name.lower() in title.lower():
                self.log.info("OPEN PRODUCT %s", title)
                self.click_element(card, f"product card '{title}'")
                return self
        raise AssertionError(f"No product card found with name containing: {name}")
