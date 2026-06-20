# Hercules + Super J Playwright POM Framework

This framework is rebuilt from:

- The uploaded system test case spreadsheet (`data/hercules_superj_system_test_cases_original.xlsx`)
- The V Web Recorder action log with 187 steps (`data/actions.txt`, `data/actions.csv`)
- The working Playwright recorder script (`data/session_recorded.py`, `data/test_session_recorded.py`)

It uses **Playwright + Python + Pytest + Page Object Model**. It does **not** use Selenium ChromeDriver, so the previous `WinError 193` / `chromedriver.exe` path issue will not happen.

## Install

```powershell
cd D:\hercules_playwright_pom_full_working
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m playwright install chromium
copy .env.example .env
```

## Run

```powershell
pytest
```

Smoke only:

```powershell
pytest -m smoke
```

Super J only:

```powershell
pytest -m superj
```

## Auth / recorded flows

Login, signup, OTP, dashboard, and the complete recorder flow are skipped by default because they depend on live OTP/account state.

To run them, update `.env`:

```env
RUN_AUTH_TESTS=true
RUN_RECORDED_FLOW=true
TEST_EMAIL=your_email@example.com
TEST_PASSWORD=your_password
TEST_SIGNUP_EMAIL=unique_email@example.com
TEST_SIGNUP_PASSWORD=Password@123
TEST_OTP=current_otp
```

Then run:

```powershell
pytest -m auth
pytest -m recorded
```

## Output

- HTML report: `reports/report.html`
- Failure screenshots: `screenshots/`
- Traces/screenshots if enabled in future: `traces/`
- Spreadsheet-derived JSON test data: `data/test_cases.json`
- Coverage summary: `docs/test_case_counts_by_module.csv`
- Manual-to-automation mapping: `docs/automation_mapping.csv`

## Important

The uploaded spreadsheet has 1,529 manual test cases. Not every manual UI/a11y/responsive row should become one separate brittle automation script. This framework converts them into maintainable POM tests and data-driven checks, while keeping optional full recorded flow for end-to-end replay.
