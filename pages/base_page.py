"""BasePage: the only place that knows how to find and use elements.

Every page class inherits from this one. Tests never contain locators.
All waiting uses explicit WebDriverWait - there is no time.sleep anywhere.
"""
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait

from config import settings
from core.retry import retry_on_stale


class BasePage:
    def __init__(self, driver, logger):
        self.driver = driver
        self.log = logger
        self.timeout = settings.TIMEOUT

    # ---------- locator helpers ----------
    @staticmethod
    def data_test(name):
        """Build a locator from the site's data-test attribute."""
        return By.CSS_SELECTOR, f'[data-test="{name}"]'

    def _wait(self, timeout=None):
        return WebDriverWait(
            self.driver,
            self.timeout if timeout is None else timeout,
            ignored_exceptions=[StaleElementReferenceException],
        )

    def open(self, path=""):
        url = settings.BASE_URL + path
        self.log.info("OPEN %s", url)
        self.driver.get(url)
        return self

    def find(self, locator, timeout=None):
        return self._wait(timeout).until(EC.presence_of_element_located(locator))

    def visible(self, locator, timeout=None):
        return self._wait(timeout).until(EC.visibility_of_element_located(locator))

    def clickable(self, locator, timeout=None):
        return self._wait(timeout).until(EC.element_to_be_clickable(locator))

    def is_visible(self, locator, timeout=3):
        try:
            self.visible(locator, timeout)
            return True
        except TimeoutException:
            return False

    def all_visible(self, locator, timeout=None):
        return self._wait(timeout).until(EC.visibility_of_all_elements_located(locator))

    def text(self, locator):
        value = self.visible(locator).text.strip()
        self.log.info("READ %s -> %r", locator[1], value)
        return value

    def texts(self, locator):
        values = [element.text.strip() for element in self.all_visible(locator)]
        self.log.info("READ MANY %s -> %d items", locator[1], len(values))
        return values

    def value(self, locator):
        return self.find(locator).get_attribute("value") or ""

    def wait_url_contains(self, fragment, timeout=None):
        self.log.info("WAIT URL contains %s", fragment)
        return self._wait(timeout).until(EC.url_contains(fragment))

    # ---------- actions ----------
    @retry_on_stale(attempts=3)
    def click(self, locator):
        self.log.info("CLICK %s", locator[1])
        self.clickable(locator).click()

    @retry_on_stale(attempts=3)
    def click_element(self, element, description="element"):
        self.log.info("CLICK %s", description)
        element.click()

    @retry_on_stale(attempts=3)
    def type(self, locator, text, clear=True):
        self.log.info("TYPE %s <- %r", locator[1], text)
        element = self.visible(locator)
        if clear:
            element.clear()
        element.send_keys(text)
        # Angular binds values on input events; make sure it received them.
        if text != "":
            try:
                self._wait(3).until(
                    lambda d: d.find_element(*locator).get_attribute("value") == str(text)
                )
            except TimeoutException:
                self.log.warning("Value was not accepted by %s", locator[1])

    def select_by_value(self, locator, value):
        self.log.info("SELECT %s <- %s", locator[1], value)
        Select(self.visible(locator)).select_by_value(value)

    def screenshot(self, path):
        self.driver.save_screenshot(str(path))
        return path
