# Toolshop Web Test Automation Framework

A Selenium + Python + pytest framework that tests
[Practice Software Testing - Toolshop](https://practicesoftwaretesting.com).
It follows the Page Object Model, runs on Chrome and Firefox, in parallel,
produces reports and logs, and runs in GitHub Actions.

> Use only the shared practice data: `customer@practicesoftwaretesting.com` /
> `welcome01`. Never enter your real name or email on this site.
>
> **Live demo help:** see `DEMO_CHEAT_SHEET.md` / `Demo_Cheat_Sheet.pdf` for a
> minute-by-minute 10-minute demo script, and `Study_Guide.pdf` for a simple
> explanation of the whole project.

---

## 1. Setup

```bash
# 1. create and activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# 2. install dependencies
pip install -r requirements.txt
```

Selenium Manager (included with Selenium 4) installs the matching browser
driver automatically. Chrome and Firefox must be installed on the machine.

Optional environment variables:

| Variable | Default | Meaning |
|----------|---------|---------|
| `TOOLSHOP_URL` | `https://practicesoftwaretesting.com` | Site under test |
| `TOOLSHOP_BROWSER` | `chrome` | Default browser |
| `TOOLSHOP_TIMEOUT` | `15` | Explicit wait timeout in seconds |

---

## 2. How to run each suite

From the project root:

```bash
# everything
pytest

# smoke suite only (7 tests)
pytest -m smoke

# regression only
pytest -m regression

# one priority level
pytest -m p1

# browser and headless options
pytest --browser chrome --headless
pytest --browser firefox --headless

# parallel on 2 browsers/workers
pytest -n 2 --browser chrome --headless

# one file / one test
pytest tests/test_login.py
pytest tests/test_login.py::test_valid_login
```

`pytest.ini` already adds: `--strict-markers`, HTML report, JUnit XML, and
`--reruns 1` (one automatic retry for flaky tests).

Outputs:

- `reports/report.html` - HTML report with a screenshot on every failure
- `reports/junit.xml` - JUnit XML for CI
- `reports/screenshots/*.png` - failure screenshots
- `logs/test_master.log`, `logs/test_gw0.log`, `logs/test_gw1.log` - one log per worker

---

## 3. Folder structure

```
fin_pro/
├── config/
│   └── settings.py          # URL, timeout, paths, load_json()
├── core/
│   ├── driver_factory.py    # creates Chrome/Firefox driver
│   ├── logger.py            # console + one file per worker
│   └── retry.py             # stale element retry helper
├── data/
│   ├── users.json           # valid user + invalid login cases
│   ├── products.json        # search terms, sort options, product to buy
│   └── addresses.json       # checkout address
├── pages/
│   ├── base_page.py         # explicit waits, click/type logging, retry
│   ├── login_page.py
│   ├── products_page.py
│   ├── product_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── conftest.py          # driver/page/logged-in fixtures + screenshot hook
│   ├── test_login.py
│   ├── test_products.py
│   ├── test_cart.py
│   └── test_checkout.py
├── .github/workflows/ci.yml
├── reports/                 # generated (kept in git with .gitkeep)
├── logs/                    # generated (kept in git with .gitkeep)
├── pytest.ini
├── requirements.txt
├── Study_Guide.pdf          # simple explanation of the whole project
└── README.md
```

---

## 4. Test suite

| File | Tests | Markers |
|------|-------|---------|
| `test_login.py` | valid login, 4 invalid logins (parametrized), logout | smoke, regression, p1, p2 |
| `test_products.py` | list, 2 searches (parametrized), 2 sorts (parametrized), details, reset | smoke, regression, p1, p2, p3 |
| `test_cart.py` | add to cart, total, change quantity, persistence | smoke, regression, p1, p2 |
| `test_checkout.py` | full purchase, reaches address step | regression, p1, p2 |

Total: **19 test cases** (counting parametrized cases). The smoke suite is
7 test cases and should finish well under 3 minutes.

---

## 5. Design decisions (for the live demo)

1. **Page Object Model + BasePage.** Every locator lives in a page class.
   If the site changes, we fix one line in `pages/`, never in a test.
2. **Explicit waits only.** `WebDriverWait` in `BasePage` waits for the state
   we need instead of sleeping a fixed time. This is faster and stable.
3. **Fixtures for setup.** `logged_in_user` and `product_in_cart` share the
   repeated steps, so tests stay short and independent.
4. **Data outside code.** Credentials and inputs come from JSON files; tests
   contain no hardcoded credentials.
5. **One logger per worker.** With `-n 2`, `gw0` and `gw1` write separate
   files, so no log lines are lost or mixed.

---

## 6. One flaky problem I met and how I fixed it (5 lines)

The product card was re-rendered by Angular right after a search, so a stored
`WebElement` sometimes became stale and `click()` failed with
`StaleElementReferenceException`. I fixed it by re-finding the element with an
explicit `WebDriverWait` inside `BasePage` and adding a `retry_on_stale`
decorator that retries the action three times. I never use `time.sleep`.
Now the search-and-open step passes on both browsers with `-n 2`.

---

## 7. How I used AI

**Prompt 1:** "Find the exact `data-test` attributes used by the Toolshop
login and product pages."
What was missing: the answer used old names like `login-btn` and `product-card`.
Fix: I inspected the site's JavaScript bundles and used the real names:
`nav-sign-in`, `email`, `login-submit`, `login-error`, `search-query`,
`search-submit`, `sort`, `product-name`, `add-to-cart`, `cart-total`,
`proceed-1`, `proceed-2`, `proceed-3`, `finish`.

**Prompt 2:** "Write a pytest conftest with a driver fixture and screenshots
on failure."
What was wrong: it put the screenshot code in every test and used `time.sleep`.
Fix: I moved it into one `pytest_runtest_makereport` hook in `conftest.py` and
replaced sleeps with `WebDriverWait`.

**Prompt 3:** "Create a GitHub Actions workflow for smoke tests on two browsers."
What was missing: artifacts were uploaded only on success and logs were ignored.
Fix: I added `if: always()` to the upload steps and uploaded `logs/` as a
separate artifact, plus a browser matrix `[chrome, firefox]`.

I understand and can explain every line in this repository.

---

## 8. Screenshots for submission (add before submitting)

1. Run `pytest -m smoke`, open `reports/report.html`, take a screenshot of the
   green summary and save it as `docs/report_pass.png` (or embed it above).
2. Push to GitHub, wait for the green CI run, and screenshot the Actions page
   as `docs/ci_green.png`.
3. For the demo: break one assertion on purpose, run that single test, and
   show the screenshot embedded in the HTML report.

---

## 9. Git history (10+ commits)

Suggested incremental commits:

1. `Add project structure and pytest configuration`
2. `Add settings and JSON test data`
3. `Add driver factory and logger`
4. `Add BasePage with explicit waits and retry`
5. `Add login page object and login tests`
6. `Add product pages and search/sort tests`
7. `Add cart page and cart tests`
8. `Add checkout page and purchase test`
9. `Add failure screenshots to HTML report`
10. `Add GitHub Actions smoke workflow`
11. `Add README and study guide`
