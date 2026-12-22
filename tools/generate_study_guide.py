"""Generate Study_Guide.pdf - a simple explanation of this project.

Run: python tools/generate_study_guide.py
"""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "Study_Guide.pdf"

styles = getSampleStyleSheet()
H1 = ParagraphStyle(
    "H1", parent=styles["Heading1"], fontSize=18, spaceAfter=10,
    textColor=colors.HexColor("#1F3864"),
)
H2 = ParagraphStyle(
    "H2", parent=styles["Heading2"], fontSize=13, spaceBefore=10, spaceAfter=6,
    textColor=colors.HexColor("#2E75B6"),
)
BODY = ParagraphStyle(
    "Body", parent=styles["BodyText"], fontSize=10, leading=14, alignment=TA_LEFT,
    spaceAfter=6,
)
SMALL = ParagraphStyle(
    "Small", parent=BODY, fontSize=9, leading=12, textColor=colors.HexColor("#444444"),
)
CODE = ParagraphStyle(
    "Code", parent=BODY, fontName="Courier", fontSize=8.5, leading=11,
    backColor=colors.HexColor("#F2F2F2"), borderPadding=4, spaceAfter=6,
)
TITLE = ParagraphStyle(
    "Title2", parent=styles["Title"], fontSize=24, spaceAfter=8,
    textColor=colors.HexColor("#1F3864"),
)

story = []


def h1(text):
    story.append(Paragraph(text, H1))


def h2(text):
    story.append(Paragraph(text, H2))


def p(text):
    story.append(Paragraph(text, BODY))


def small(text):
    story.append(Paragraph(text, SMALL))


def code(text):
    story.append(Paragraph(text.replace("\n", "<br/>"), CODE))


def bullets(items):
    for item in items:
        story.append(Paragraph(f"-&nbsp; {item}", BODY))
    story.append(Spacer(1, 4))


def table(rows, widths):
    t = Table(rows, colWidths=widths, repeatRows=1)
    t.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F3864")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 8.5),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#AAAAAA")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F2F6FA")]),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 3),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ]
        )
    )
    story.append(t)
    story.append(Spacer(1, 8))


def cell(text):
    return Paragraph(text, SMALL)


# ---------------------------------------------------------------- Page 1
story.append(Paragraph("Web Test Automation - Graduation Project", TITLE))
p("<b>Study Guide: the project explained in simple words</b>")
p(
    "This PDF explains what the project is, why every file exists, how the code "
    "works, and what you should be able to say in the live demo. Read it together "
    "with the README in the <b>fin_pro</b> folder."
)

h2("1. What is the project?")
p(
    "We build a robot that uses a web browser like a human. The robot opens the "
    "Toolshop practice shop, clicks buttons, types text, checks results, and reports "
    "whether everything worked. This is called <b>web test automation</b>."
)
p(
    "Site under test: https://practicesoftwaretesting.com<br/>"
    "Practice user: customer@practicesoftwaretesting.com / welcome01<br/>"
    "Never use your real name or email there - the data is shared with other students."
)

h2("2. What must the final project do?")
p(
    "It must test at least 15 things, work on Chrome and Firefox, run two tests at "
    "the same time, create a report with screenshots when tests fail, write logs, "
    "and run automatically on GitHub when you push code."
)

h2("3. The tools we use")
table(
    [
        [cell("Tool"), cell("What it does (simple)")],
        [cell("Selenium"), cell("Drives a real browser: opens pages, clicks, types.")],
        [cell("Python"), cell("The programming language we write the tests in.")],
        [cell("pytest"), cell("Finds tests, runs them, and reports pass/fail.")],
        [cell("Page Object Model"), cell("A style: each web page gets its own Python file.")],
        [cell("GitHub Actions"), cell("A free robot on GitHub that runs tests after each push.")],
    ],
    [4 * cm, 12 * cm],
)

story.append(PageBreak())

# ---------------------------------------------------------------- Page 2
h1("4. The 12 requirements, in plain words")
table(
    [
        [cell("#"), cell("Requirement"), cell("What it means for you")],
        [cell("1"), cell("Structure"), cell("Folders: config, core, pages, data, tests. A BasePage. No locators inside tests.")],
        [cell("2"), cell("Tests"), cell("At least 15 tests: login, products, sort, search, cart, and a full purchase.")],
        [cell("3"), cell("Test data"), cell("Credentials and inputs in JSON files. At least 2 parametrized tests.")],
        [cell("4"), cell("Fixtures"), cell("Reusable setup in conftest.py: driver, pages, logged-in user.")],
        [cell("5"), cell("Markers"), cell("smoke / regression / p1 / p2 / p3 registered. Smoke = 5-8 fast tests.")],
        [cell("6"), cell("Flaky handling"), cell("Only explicit waits (no sleep). Retry for stale elements. 5 lines in README.")],
        [cell("7"), cell("Reporting"), cell("HTML report with screenshot on each failed test + JUnit XML.")],
        [cell("8"), cell("Logging"), cell("Console + one file per worker. Every click and type is logged.")],
        [cell("9"), cell("Parallel / browsers"), cell("--browser chrome|firefox, --headless, suite passes with -n 2.")],
        [cell("10"), cell("CI/CD"), cell("GitHub Actions on push and PR, smoke on both browsers, artifacts even on failure.")],
        [cell("11"), cell("README"), cell("Setup, commands, structure, report screenshot, green CI screenshot.")],
        [cell("12"), cell("AI assistant"), cell("'How I used AI': 3 prompts, what was wrong, how you fixed it.")],
    ],
    [0.9 * cm, 3.2 * cm, 12 * cm],
)
p(
    "Submission: a GitHub link with at least 10 commits, a green latest Actions run, "
    "and a 10-minute live demo."
)

story.append(PageBreak())

# ---------------------------------------------------------------- Page 3
h1("5. Folder structure - why each folder exists")
table(
    [
        [cell("Folder / file"), cell("Job")],
        [cell("config/settings.py"), cell("One place for URL, timeout, paths and load_json(). Change here, not in tests.")],
        [cell("core/driver_factory.py"), cell("Builds a Chrome or Firefox driver. Selenium Manager handles the driver binary.")],
        [cell("core/logger.py"), cell("Makes a logger that writes to console and to logs/test_<worker>.log.")],
        [cell("core/retry.py"), cell("retry_on_stale decorator: try an action again if the page re-rendered.")],
        [cell("data/*.json"), cell("All test inputs: users, search words, address. No hardcoded data in tests.")],
        [cell("pages/*.py"), cell("One class per page. All locators live here. This is the Page Object Model.")],
        [cell("tests/conftest.py"), cell("Fixtures + a hook that adds a screenshot to the report on failure.")],
        [cell("tests/test_*.py"), cell("The actual checks. They only call page methods and assert results.")],
        [cell(".github/workflows/ci.yml"), cell("Instructions for GitHub: run smoke on chrome and firefox, upload artifacts.")],
        [cell("pytest.ini"), cell("Registers markers and sets default options (report, XML, strict markers, reruns).")],
        [cell("Study_Guide.pdf"), cell("This document - your explanation of the project.")],
    ],
    [4.6 * cm, 11.5 * cm],
)

h2("The layering rule")
p(
    "test file &rarr; page object &rarr; BasePage &rarr; Selenium &rarr; browser. "
    "A test never touches Selenium directly. If a locator breaks, you fix exactly "
    "one place: the page class."
)

story.append(PageBreak())

# ---------------------------------------------------------------- Page 4
h1("6. How the code works, step by step")
h2("A single test, explained")
code(
    "def test_valid_login(login_page):\n"
    "    user = USERS['valid_user']          # read data from JSON\n"
    "    login_page.open_from_header()       # click the Sign in link\n"
    "    login_page.login(email, password)   # type + click Submit\n"
    "    assert login_page.is_logged_in()    # check the result"
)
p(
    "pytest sees the name <b>test_valid_login</b> and runs it. The parameter "
    "<b>login_page</b> is a fixture: pytest creates it for us before the test "
    "and destroys it afterwards."
)

h2("What happens behind the scenes")
bullets(
    [
        "The driver fixture opens a browser (setup) and closes it after the test (teardown).",
        "The login_page fixture wraps that browser in a LoginPage object.",
        "LoginPage calls BasePage.type() and BasePage.click() - these log every action.",
        "BasePage waits with WebDriverWait until each element is ready.",
        "The assert checks reality. If it fails, the hook saves a screenshot.",
    ]
)

h2("Page Object Model (POM)")
p(
    "Imagine each web page as a class. The class knows all selectors and actions "
    "of that page. Tests read like human sentences: open, search, add to cart, pay. "
    "This keeps tests short and makes changes cheap."
)

story.append(PageBreak())

# ---------------------------------------------------------------- Page 5
h1("7. Selenium in simple terms")
h2("Driver")
p(
    "The driver is the remote control for the browser. Selenium starts a real "
    "Chrome/Firefox window and sends commands to it. We create one driver per test "
    "so tests stay independent."
)

h2("Locators - how we find elements")
p(
    "A locator is an address of a button or field. Our first choice is the "
    "attribute <b>data-test</b> because the site added it specially for testers. "
    "Example: [data-test=\"email\"] finds the email field. We avoid long XPath."
)
table(
    [
        [cell("Element"), cell("data-test name")],
        [cell("Sign in link"), cell("nav-sign-in")],
        [cell("Email / password / submit"), cell("email, login-submit, login-error")],
        [cell("Search field / button"), cell("search-query, search-submit, search-reset")],
        [cell("Sort dropdown"), cell("sort (values: name,asc / price,desc ...)")],
        [cell("Product name / price"), cell("product-name, product-price")],
        [cell("Add to cart / quantity"), cell("add-to-cart, quantity")],
        [cell("Cart total / proceed"), cell("cart-total, proceed-1")],
        [cell("Checkout steps"), cell("proceed-2, proceed-3, payment-method, finish")],
        [cell("Confirmation"), cell("payment-success-message")],
    ],
    [6 * cm, 10 * cm],
)

h2("Explicit waits and stale elements")
p(
    "The shop is an Angular app: it redraws parts of the page while we work. "
    "A saved element can become <b>stale</b> (like a stale link to an old version "
    "of the page). We solve this two ways: (1) always re-find elements with "
    "WebDriverWait in BasePage, and (2) retry_on_stale tries the action three times. "
    "We never use time.sleep - sleeping is slow and still unreliable."
)

story.append(PageBreak())

# ---------------------------------------------------------------- Page 6
h1("8. pytest in simple terms")
table(
    [
        [cell("Concept"), cell("Meaning")],
        [cell("Test function"), cell("A function named test_... with one assert or more.")],
        [cell("Fixture"), cell("A function that prepares something (driver, logged-in user). Named in conftest.py.")],
        [cell("conftest.py"), cell("Special file: pytest loads it automatically. Fixtures here are visible to all tests.")],
        [cell("Marker"), cell("A label: smoke, regression, p1, p2, p3. Select with -m smoke.")],
        [cell("Parametrize"), cell("Run the same test with different data - that is how we get 4 invalid login tests.")],
        [cell("assert"), cell("Check a condition. If false, the test fails and a screenshot is taken.")],
        [cell("--strict-markers"), cell("Typos in marker names become errors instead of being ignored.")],
    ],
    [3.6 * cm, 12.5 * cm],
)

h2("Our markers")
bullets(
    [
        "<b>smoke</b> - 7 quick, important tests, under 3 minutes.",
        "<b>regression</b> - all the slower checks.",
        "<b>p1</b> - critical flows (login, cart, purchase). <b>p2</b> - medium. <b>p3</b> - low.",
    ]
)

h2("Fixtures we wrote")
bullets(
    [
        "<b>driver</b>: opens/closes the browser (setup and teardown).",
        "<b>login_page, products_page, product_page, cart_page, checkout_page</b>: page objects.",
        "<b>logged_in_user</b>: logs in once with data from users.json.",
        "<b>product_in_cart</b>: searches a product, opens it, adds it to the cart.",
    ]
)

story.append(PageBreak())

# ---------------------------------------------------------------- Page 7
h1("9. Reports, logs and screenshots")
h2("HTML report")
p(
    "After a run, open reports/report.html. It shows a summary table: passed, "
    "failed, skipped. When a test fails, the report embeds a screenshot so you can "
    "see what the browser looked like at that moment. It is self-contained, so you "
    "can send the single file to your teacher."
)

h2("JUnit XML")
p(
    "reports/junit.xml is a machine-readable result file. GitHub and other CI "
    "tools understand it. It is required by the assignment."
)

h2("Logs")
p(
    "Every click and type is logged with a timestamp. With two parallel workers "
    "we get two files: test_gw0.log and test_gw1.log. A separate logger for each "
    "worker prevents the lines from mixing. This is why requirement 8 says "
    "'one file per parallel worker'."
)

h2("The screenshot hook")
p(
    "pytest_runtest_makereport in conftest.py runs after every test phase. If the "
    "'call' phase failed and a driver exists, it saves driver.save_screenshot() "
    "into reports/screenshots and attaches the image to the HTML report. You write "
    "this once, not in every test."
)

h2("Retries")
p(
    "The --reruns 1 option in pytest.ini gives a failing test one automatic second "
    "chance. This is allowed by the assignment for the final green CI run, but it "
    "does not replace fixing real locator problems."
)

story.append(PageBreak())

# ---------------------------------------------------------------- Page 8
h1("10. Parallel, browsers and CI")
h2("Cross-browser")
p(
    "--browser chrome and --browser firefox are custom options we add in "
    "pytest_addoption (conftest.py). The driver_factory reads the value and creates "
    "the right driver. --headless hides the window, which is needed on CI servers."
)

h2("Parallel")
p(
    "pytest -n 2 uses pytest-xdist to start two workers (gw0 and gw1). Each worker "
    "gets its own browser and its own log file. Tests must not share state, which "
    "is why we create a fresh driver per test."
)

h2("GitHub Actions (the CI robot)")
p(
    "The file .github/workflows/ci.yml says: when someone pushes or opens a pull "
    "request, check out the code, install Python and the requirements, then run "
    "pytest -m smoke --headless -n 2 once for chrome and once for Firefox (a matrix)."
)
bullets(
    [
        "<b>if: always()</b> on the upload steps means reports and logs are uploaded even when tests fail.",
        "Uploaded files are called artifacts; you can download them from the Actions page.",
        "The latest run must be green before you submit (one rerun is allowed).",
    ]
)

story.append(PageBreak())

# ---------------------------------------------------------------- Page 9
h1("11. Command cheat sheet")
code(
    "pip install -r requirements.txt\n\n"
    "pytest                              # all tests\n"
    "pytest -m smoke                     # 7 fast tests\n"
    "pytest -m regression                # all slower tests\n"
    "pytest -m p1                        # only critical tests\n"
    "pytest --browser chrome --headless  # one browser, no window\n"
    "pytest --browser firefox --headless\n"
    "pytest -n 2 --browser chrome --headless   # parallel\n"
    "pytest tests/test_login.py          # one file\n"
    "pytest tests/test_login.py::test_valid_login\n\n"
    "python tools/generate_study_guide.py    # rebuild this PDF"
)
p(
    "Reports: reports/report.html and reports/junit.xml. Logs: logs/*.log. "
    "Screenshots of failures: reports/screenshots/*.png"
)

h2("Before you submit")
bullets(
    [
        "Push at least 10 commits that show your progress.",
        "Make sure the latest GitHub Actions run is green.",
        "Add a screenshot of a passing report and a green CI run to the README.",
        "Read 'How I used AI' in README and be ready to explain every file.",
    ]
)

story.append(PageBreak())

# ---------------------------------------------------------------- Page 10
h1("12. Glossary - small dictionary")
table(
    [
        [cell("Word"), cell("Simple meaning")],
        [cell("Framework"), cell("A ready-made structure so you do not write everything from zero.")],
        [cell("Locator"), cell("An address used to find a button or field on the page.")],
        [cell("WebDriver"), cell("The program that talks to the browser.")],
        [cell("Headless"), cell("Browser runs without a visible window.")],
        [cell("Fixture"), cell("Setup code pytest runs for you before a test.")],
        [cell("Teardown"), cell("Clean-up code pytest runs after a test (close browser).")],
        [cell("Marker"), cell("A label used to select a group of tests.")],
        [cell("Parametrize"), cell("Run one test many times with different inputs.")],
        [cell("Assert"), cell("A check: if it is false, the test fails.")],
        [cell("Stale element"), cell("A saved element that no longer matches the page after a redraw.")],
        [cell("Flaky test"), cell("A test that sometimes passes and sometimes fails for no real reason.")],
        [cell("Artifact"), cell("A file uploaded by CI (report, log) that you can download.")],
        [cell("CI / CD"), cell("Automatically testing and delivering code after every change.")],
    ],
    [3.6 * cm, 12.5 * cm],
)

story.append(PageBreak())

# ---------------------------------------------------------------- Page 11
h1("13. Live demo - what to say")
p(
    "You have 10 minutes. Suggested order: (1) run the smoke suite, (2) show the "
    "HTML report, (3) break one test on purpose and show its screenshot, "
    "(4) explain one design decision."
)

h2("Short answers to likely questions")
bullets(
    [
        "<b>Why Page Object Model?</b> Locators live in one place. If the site changes, I fix one page class, not many tests.",
        "<b>Why explicit waits?</b> The site loads data asynchronously. Waiting for a condition is faster and more reliable than sleeping.",
        "<b>Why no sleep?</b> A fixed sleep is either too short (flaky) or too long (slow). WebDriverWait waits exactly as long as needed.",
        "<b>Why fixtures?</b> They remove repeated setup and keep tests independent, which is required for parallel runs.",
        "<b>Why data in JSON?</b> No hardcoded credentials, and I can add cases without touching test code.",
        "<b>Why one log per worker?</b> Two parallel processes writing to one file would mix lines and lose information.",
        "<b>Why artifacts on failure?</b> A failed CI run is exactly when you need the report and logs to debug.",
    ]
)

h2("How I used AI (also in README)")
bullets(
    [
        "Prompt 1: ask for exact data-test names. Answer had old names; I checked the site's JS and used the real ones.",
        "Prompt 2: ask for conftest with driver and screenshots. Answer used sleep and per-test screenshots; I moved the hook to conftest and used WebDriverWait.",
        "Prompt 3: ask for GitHub Actions. Answer skipped logs and uploaded only on success; I added a browser matrix and if: always() uploads.",
        "I can explain every line I submitted.",
    ]
)
small("End of guide. Good luck with your project and demo!")


def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#666666"))
    canvas.drawString(2 * cm, 1.2 * cm, "Web Test Automation - Study Guide")
    canvas.drawRightString(A4[0] - 2 * cm, 1.2 * cm, f"Page {doc.page}")
    canvas.restoreState()


doc = SimpleDocTemplate(
    str(OUT),
    pagesize=A4,
    leftMargin=2 * cm,
    rightMargin=2 * cm,
    topMargin=1.8 * cm,
    bottomMargin=1.8 * cm,
    title="Web Test Automation - Study Guide",
    author="Graduation Project",
)
doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)
print(f"Created: {OUT}")
