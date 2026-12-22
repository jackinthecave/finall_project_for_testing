# 10-Minute Live Demo - Cheat Sheet

Keep this open (or `Demo_Cheat_Sheet.pdf`) during the call.
Folder: `C:\Users\JACK\Desktop\fin_pro`

## Before starting
- [ ] Open VS Code in `fin_pro`, terminal ready
- [ ] Chrome installed (yes), internet working (Toolshop is live)
- [ ] Screen share set to VS Code / terminal window
- [ ] Have `reports/report.html` from a green run as backup

---

## 0:00 - 0:30 | Intro (what to say)
"This is my graduation project for the Automation Web with Selenium and Python
course. I built a test automation framework in Python + pytest + Selenium for the
Toolshop practice website. It has 19 test cases, runs on Chrome and Firefox in
parallel, creates an HTML report with screenshots on failure, writes logs, and
runs automatically in GitHub Actions."

## 0:30 - 2:30 | Architecture (show folders)
- `config/settings.py` - URL, timeout, paths, JSON loader
- `core/` - driver factory, logger (one file per worker), stale-element retry
- `data/*.json` - credentials, search words, address (no hardcoded data in tests)
- `pages/` - Page Object Model; every locator lives here, `BasePage` has explicit waits
- `tests/conftest.py` - fixtures (driver, pages, logged-in user) + failure-screenshot hook
- `.github/workflows/ci.yml` - smoke on Chrome & Firefox, artifacts even on failure

**Design decision to explain:** "All locators live in page classes. If the site
changes, I fix one line in one page file, never in the tests. BasePage uses
WebDriverWait and a retry helper for stale elements — no time.sleep."

## 2:30 - 5:00 | Run the smoke suite live
```bash
pytest -m smoke
```
7 fast tests, browser visible so they see the clicks and typing.
(Headless + parallel version: `pytest -m smoke --browser chrome --headless -n 2`)

## 5:00 - 6:00 | Show the report
Open `reports/report.html` in Chrome:
- green summary (7 passed)
- markers: smoke / regression / p1 / p2 / p3 with `--strict-markers`
- `reports/junit.xml` (for CI) and `logs/test_*.log` (every click and type)

## 6:00 - 8:00 | Break one test on purpose
1. In VS Code open `pages/login_page.py`, change:
   ```python
   EMAIL = BasePage.data_test("email")
   ```
   to:
   ```python
   EMAIL = BasePage.data_test("email_wrong")
   ```
2. Run:
   ```bash
   pytest tests/test_login.py::test_valid_login --reruns 0
   ```
3. Open `reports/report.html` -> **FAILURES** -> show the **embedded screenshot**
   and `reports/screenshots/...png`.
4. Say: "Because locators live in one place, fixing that single line fixes every
   test that uses the email field."
5. **Press Ctrl+Z** to restore the file.

## 8:00 - 9:00 | Explain one design decision
"Page Object Model + explicit waits. A test only calls page methods like
`login_page.login(email, password)` and asserts the result. `BasePage` waits with
`WebDriverWait` for the exact condition it needs, and `retry_on_stale` re-runs an
action if Angular redraws the element. No fixed sleeps, so the suite is fast and
stable — smoke finishes in under 3 minutes even with `-n 2`."

## 9:00 - 10:00 | Wrap up / show CI
Show `.github/workflows/ci.yml` and the green Actions run (if pushed), then
`Study_Guide.pdf` and `README.md` ("How I used AI" section).

---

## Quick answers if asked
| Question | Answer |
|---|---|
| Why POM? | Locators in one place; cheap maintenance. |
| Why no `time.sleep`? | Slow and unreliable; explicit waits wait exactly as long as needed. |
| Why fixtures? | Share setup, keep tests independent (required for `-n 2`). |
| Why JSON data? | No hardcoded credentials; easy to add cases with `@parametrize`. |
| Why one log per worker? | Two parallel workers writing to one file would mix lines. |
| Why artifacts on failure? | Failed CI run is when you need the report and logs most. |
| Why `--reruns 1`? | Allowed for flaky shared site; final CI run is green. |

## Quick commands
```bash
pytest                                   # all 19 tests
pytest -m smoke                          # 7 smoke tests (<3 min)
pytest -n 2 --browser chrome --headless  # parallel
pytest --browser firefox --headless      # Firefox (installed on CI)
pytest tests/test_login.py::test_valid_login --reruns 0
python tools/generate_study_guide.py     # rebuild Study_Guide.pdf
```
