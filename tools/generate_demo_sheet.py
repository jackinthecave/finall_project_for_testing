"""Generate Demo_Cheat_Sheet.pdf - one-page helper for the live demo.

Run: python tools/generate_demo_sheet.py
"""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "Demo_Cheat_Sheet.pdf"

base = getSampleStyleSheet()
H1 = ParagraphStyle("H1", parent=base["Heading1"], fontSize=15, spaceAfter=4,
                    textColor=colors.HexColor("#1F3864"))
H2 = ParagraphStyle("H2", parent=base["Heading2"], fontSize=10, spaceBefore=6,
                    spaceAfter=2, textColor=colors.HexColor("#2E75B6"))
B = ParagraphStyle("B", parent=base["BodyText"], fontSize=8.5, leading=11, spaceAfter=2)
C = ParagraphStyle("C", parent=B, fontName="Courier", fontSize=8, leading=10,
                   backColor=colors.HexColor("#F2F2F2"), borderPadding=3)
S = ParagraphStyle("S", parent=B, fontSize=8, leading=10,
                   textColor=colors.HexColor("#444444"))

story = []


def h1(t): story.append(Paragraph(t, H1))
def h2(t): story.append(Paragraph(t, H2))
def p(t): story.append(Paragraph(t, B))
def code(t): story.append(Paragraph(t.replace("\n", "<br/>"), C))
def small(t): story.append(Paragraph(t, S))
def bullets(items):
    for i in items:
        story.append(Paragraph(f"-&nbsp; {i}", B))


h1("10-Minute Live Demo - Cheat Sheet")
small("Folder: C:\\Users\\JACK\\Desktop\\fin_pro &nbsp;|&nbsp; Keep this PDF or DEMO_CHEAT_SHEET.md open during the call.")

h2("0:00 - 0:30 | Intro")
p("\"This is my graduation project for the Automation Web with Selenium and Python course. "
  "I built a framework in Python + pytest + Selenium for the Toolshop practice site. "
  "It has 19 test cases, runs on Chrome and Firefox in parallel, creates an HTML report with "
  "screenshots on failure, writes logs, and runs automatically in GitHub Actions.\"")

h2("0:30 - 2:30 | Architecture (show the folders)")
bullets([
    "<b>config/settings.py</b> - URL, timeout, paths, JSON loader.",
    "<b>core/</b> - driver factory, logger (one file per worker), stale-element retry.",
    "<b>data/*.json</b> - credentials, search words, address (no hardcoded data in tests).",
    "<b>pages/</b> - Page Object Model; all locators here; BasePage has explicit waits.",
    "<b>tests/conftest.py</b> - fixtures + failure-screenshot hook.",
    "<b>.github/workflows/ci.yml</b> - smoke on Chrome &amp; Firefox, artifacts even on failure.",
])

h2("2:30 - 5:00 | Run the smoke suite live (browser visible)")
code("cd C:\\Users\\JACK\\Desktop\\fin_pro\npytest -m smoke")
p("7 fast tests. Headless + parallel version: <font face='Courier'>pytest -m smoke --browser chrome --headless -n 2</font>")

h2("5:00 - 6:00 | Show the report")
bullets([
    "Open <b>reports/report.html</b> in Chrome: green summary (7 passed).",
    "Show <b>reports/junit.xml</b> (for CI) and <b>logs/test_*.log</b> (every click and type).",
    "Markers: smoke / regression / p1 / p2 / p3 with --strict-markers.",
])

h2("6:00 - 8:00 | Break one test on purpose")
code("1) pages/login_page.py: change EMAIL = BasePage.data_test(\"email\")\n"
     "                         to   EMAIL = BasePage.data_test(\"email_wrong\")\n"
     "2) pytest tests/test_login.py::test_valid_login --reruns 0\n"
     "3) reports/report.html -> FAILURES -> show embedded screenshot\n"
     "4) Ctrl+Z in VS Code to restore the file")
p("Say: \"Because all locators live in one place, fixing that single line fixes every test that uses the email field.\"")

h2("8:00 - 9:00 | Explain one design decision")
p("\"Page Object Model + explicit waits. A test only calls page methods like "
  "login_page.login(email, password) and asserts the result. BasePage uses WebDriverWait "
  "for the exact condition it needs, and retry_on_stale re-runs an action if Angular "
  "redraws the element. No fixed sleeps, so smoke finishes in under 3 minutes even with -n 2.\"")

h2("9:00 - 10:00 | Wrap up")
p("Show <b>.github/workflows/ci.yml</b> and the green Actions run, then <b>Study_Guide.pdf</b> and the \"How I used AI\" section in README.")

h2("Quick answers")
rows = [
    [Paragraph("<b>Question</b>", S), Paragraph("<b>Answer</b>", S)],
    [Paragraph("Why POM?", S), Paragraph("Locators in one place; cheap maintenance.", S)],
    [Paragraph("Why no sleep?", S), Paragraph("Explicit waits wait exactly as long as needed.", S)],
    [Paragraph("Why fixtures?", S), Paragraph("Share setup, keep tests independent for -n 2.", S)],
    [Paragraph("Why JSON data?", S), Paragraph("No hardcoded credentials; easy @parametrize.", S)],
    [Paragraph("One log per worker?", S), Paragraph("Two parallel workers would mix log lines.", S)],
    [Paragraph("Artifacts on failure?", S), Paragraph("Failed CI run is when you need report + logs.", S)],
]
t = Table(rows, colWidths=[4.2 * cm, 12 * cm])
t.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F3864")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#AAAAAA")),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 4),
    ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ("TOPPADDING", (0, 0), (-1, -1), 2),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F2F6FA")]),
]))
story.append(t)
story.append(Spacer(1, 4))
small("Commands: pytest  |  pytest -m smoke  |  pytest -n 2 --browser chrome --headless  |  pytest --browser firefox --headless  |  python tools/generate_study_guide.py")

doc = SimpleDocTemplate(
    str(OUT), pagesize=A4, leftMargin=1.7 * cm, rightMargin=1.7 * cm,
    topMargin=1.3 * cm, bottomMargin=1.3 * cm, title="Demo Cheat Sheet",
)
doc.build(story)
print(f"Created: {OUT}")
