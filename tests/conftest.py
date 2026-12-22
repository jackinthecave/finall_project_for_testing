"""Shared fixtures and hooks for the whole test suite.

Fixtures (setup/teardown), page objects and the logged-in user all live here.
Tests only ask for the fixtures they need by name.
"""
import pytest

from config import settings
from core.driver_factory import create_driver
from core.logger import get_logger
from pages import (
    CartPage,
    CheckoutPage,
    LoginPage,
    ProductPage,
    ProductsPage,
)


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=settings.DEFAULT_BROWSER,
        choices=["chrome", "firefox"],
        help="Browser to use: chrome or firefox",
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run the browser without a visible window",
    )


def _worker_id(request) -> str:
    """Return gw0/gw1/... under xdist, 'master' for a normal run."""
    return getattr(request.config, "workerinput", {}).get("workerid", "master")


@pytest.fixture
def logger(request):
    return get_logger(_worker_id(request))


@pytest.fixture
def driver(request, logger):
    """Create one browser per test and always close it afterwards."""
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    logger.info("SETUP   driver browser=%s headless=%s", browser, headless)
    instance = create_driver(browser=browser, headless=headless)
    yield instance
    logger.info("TEARDOWN driver")
    instance.quit()


@pytest.fixture
def login_page(driver, logger):
    return LoginPage(driver, logger)


@pytest.fixture
def products_page(driver, logger):
    return ProductsPage(driver, logger)


@pytest.fixture
def product_page(driver, logger):
    return ProductPage(driver, logger)


@pytest.fixture
def cart_page(driver, logger):
    return CartPage(driver, logger)


@pytest.fixture
def checkout_page(driver, logger):
    return CheckoutPage(driver, logger)


@pytest.fixture
def logged_in_user(login_page, logger):
    """Login once and share the session with tests that need it."""
    user = settings.load_json("users.json")["valid_user"]
    login_page.open()
    login_page.login(user["email"], user["password"])
    assert login_page.is_logged_in(), "Login with the practice user did not succeed"
    logger.info("Logged in as %s", user["email"])
    yield user


@pytest.fixture
def product_in_cart(logged_in_user, products_page, product_page, cart_page):
    """Search a product, open it, add it to the cart and return the cart page."""
    product = settings.load_json("products.json")["product_to_buy"]
    products_page.open()
    products_page.search(product["query"])
    products_page.open_product_by_name(product["query"])
    product_page.add_to_cart(product["quantity"])
    # Use the SPA header link: a full page load makes the app re-fetch the
    # cart from the API and the shared practice site can lose it.
    cart_page.open_from_header()
    return cart_page


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach a screenshot to the HTML report for every failed test."""
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)

    if report.when != "call" or not report.failed:
        return

    instance = item.funcargs.get("driver")
    if instance is None:
        return

    settings.ensure_dirs()
    safe_name = report.nodeid.replace("::", "_").replace("/", "_").replace("\\", "_")
    screenshot = settings.SCREENSHOT_DIR / f"{safe_name}.png"
    try:
        instance.save_screenshot(str(screenshot))
    except Exception:
        return

    try:
        from pytest_html import extras

        report.extra = getattr(report, "extra", []) + [extras.image(str(screenshot))]
    except Exception:
        pass  # The screenshot file still exists in reports/screenshots/
