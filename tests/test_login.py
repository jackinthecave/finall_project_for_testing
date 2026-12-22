"""Login tests: one valid flow and four invalid variants (data driven)."""
import pytest

from config import settings

USERS = settings.load_json("users.json")


@pytest.mark.smoke
@pytest.mark.p1
def test_valid_login(login_page):
    user = USERS["valid_user"]
    login_page.open()  # a fresh driver starts on about:blank
    login_page.open_from_header()
    login_page.login(user["email"], user["password"])
    assert login_page.is_logged_in()


@pytest.mark.regression
@pytest.mark.p2
@pytest.mark.parametrize(
    "case", USERS["invalid_logins"], ids=[case["reason"] for case in USERS["invalid_logins"]]
)
def test_invalid_login_shows_error(login_page, case):
    login_page.open()
    login_page.login(case["email"], case["password"])
    assert not login_page.is_logged_in(timeout=3)

    # Server errors use login-error; client validation uses the field errors.
    visible_error = any(
        login_page.is_visible(locator, timeout=3)
        for locator in (
            login_page.ERROR,
            login_page.data_test("email-error"),
            login_page.data_test("password-error"),
        )
    )
    assert visible_error, f"No error message shown for: {case['reason']}"


@pytest.mark.regression
@pytest.mark.p2
def test_logout(login_page, logged_in_user):
    login_page.logout()
    assert login_page.is_visible(login_page.SIGN_IN_LINK)
