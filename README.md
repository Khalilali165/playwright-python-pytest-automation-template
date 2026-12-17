# Playwright Python UI Automation Template

A reusable browser UI automation starter built with **Python, Playwright and Pytest**. It includes Page Object Model examples, direct Playwright Codegen workflow, cross-browser execution, HTML/Allure reporting and failure evidence.

> The included sample tests target the public SauceDemo demo application. When using another website, update `.env`, then replace or adapt the sample page objects, locators, test data and expected results for that application.

## Included capabilities

- Python + Playwright + Pytest
- Page Object Model (`BasePage` and sample `LoginPage`)
- Chromium, Firefox and WebKit execution
- Playwright Codegen and Inspector (direct CLI workflow)
- Reusable assertions and locator helpers
- ARIA snapshot capture and comparison (approved baselines are not overwritten by normal test runs)
- HTML and Allure reports
- Failure screenshots, videos, traces and execution logs
- GitHub Actions example workflow

**Not included:** Excel reporting, API testing, Word-based test execution, Pytest JSON reporting and visual regression testing.

## Requirements

- Python 3.10 or newer
- Java 11+ only if you want to use the Allure CLI
- Internet access for installing Python dependencies and browser binaries

## Windows setup

Run these commands from the project folder in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
playwright install
Copy-Item .env.example .env
```

If PowerShell blocks virtual-environment activation, use an approved execution-policy approach for your machine or run the environment's Python executable directly.

## Configure the target application

Edit `.env`:

```env
BASE_URL=https://www.saucedemo.com/
HEADLESS=true
DEFAULT_TIMEOUT=10000
NAVIGATION_TIMEOUT=30000
TEST_USERNAME=standard_user
TEST_PASSWORD=secret_sauce
```

The values above are public SauceDemo demo credentials. Replace them with test credentials for your authorized test environment. Keep `.env` private; it is excluded by `.gitignore`. Do not commit production credentials, tokens or other secrets.

The supplied sample page objects and tests use SauceDemo-specific selectors and expected behavior. Changing `BASE_URL` alone does not convert those tests to another application; update the locators, page objects, test data and assertions too.

## Run tests

Run all tests on the configured default browser (Chromium):

```powershell
python -m pytest tests/ui -v --browser chromium
```

Run on Firefox or WebKit:

```powershell
python -m pytest tests/ui -v --browser firefox
python -m pytest tests/ui -v --browser webkit
```

Run the cross-browser suite:

```powershell
python -m pytest tests/ui -v --browser chromium --browser firefox --browser webkit
```

Run selected test groups:

```powershell
python -m pytest -m smoke -v --browser chromium
python -m pytest -m regression -v --browser chromium
```

## Playwright Codegen

Generate a Python Pytest test directly into `tests/ui/` (choose a new filename):

```powershell
python -m playwright codegen --target python-pytest --browser chromium --viewport-size "1920,1080" -o tests/ui/test_my_feature.py https://your-test-site.example/
```

Use the browser and Inspector to record actions and generate code. Close the recording session when finished. Review the generated test, replace brittle selectors where needed, add meaningful assertions, and refactor reusable actions into Page Objects. Then run it:

```powershell
python -m pytest tests/ui/test_my_feature.py -v --browser chromium
```

Do not overwrite an existing test file unless you have backed it up or intentionally want to replace it.

## HTML report

```powershell
python -m pytest tests/ui -v --browser chromium --html=reports/test-report.html --self-contained-html
```

Open `reports/test-report.html` in a browser.

## Allure report

```powershell
python -m pytest tests/ui -v --browser chromium --alluredir=allure-results
allure generate allure-results --clean -o allure-report
allure open allure-report
```

Alternatively, run `allure serve allure-results`. Allure CLI requires Java and a separately installed Allure command-line tool.

## Playwright Trace Viewer

The framework automatically starts Trace Recording for each test and saves a trace ZIP archive when a test fails.

**No additional command or configuration is required to record failure traces.**

Trace files are saved in the `traces/` directory.

To open a saved trace, run:

```powershell
python -m playwright show-trace ".\traces\your-trace-file.zip"
```

Replace `your-trace-file.zip` with the actual ZIP filename generated inside the `traces/` directory.

Trace Viewer allows you to inspect:

- Browser actions and their execution timeline
- DOM snapshots
- Network activity
- Screenshots captured during execution
- Source information and errors

**Note:** Successful test traces are not retained by the current configuration. Only failed test traces are saved.

Trace files may contain URLs, page content, DOM snapshots and other sensitive test data. Review them before sharing or publishing.

## ARIA snapshots

The checked-in file in `snapshots/` is an approved baseline for the SauceDemo login page. Normal tests compare the current page against this baseline and do not rewrite it.

To intentionally create or update a baseline from a test or a small maintenance script, call:

```python
manager.capture_aria_snapshot("saucedemo_login", overwrite=True)
```

Only approve a new baseline after reviewing the change. An ARIA snapshot comparison is not a complete accessibility audit or WCAG conformance assessment.

## Project structure

```text
Playwright-Automation-Template/
├── .github/workflows/       # Example CI workflow
├── config/                  # Environment-based settings
├── pages/                   # Page Object classes
├── tests/ui/                # Browser UI tests
├── tests/unit/               # Unit-test space
├── test_data/               # Test-data space
├── utilities/               # Logging and snapshot helpers
├── snapshots/               # Approved ARIA baselines
├── reports/                 # Generated HTML reports
├── screenshots/             # Failure screenshots
├── videos/                  # Browser recordings
├── traces/                  # Failure trace archives
├── logs/                    # Execution logs
├── allure-results/          # Allure raw results
├── conftest.py              # Shared Pytest fixtures and hooks
├── pytest.ini               # Pytest configuration
├── requirements.txt         # Python dependencies
├── .env.example             # Safe configuration template
└── README.md
```

## Working with another application

1. Create `.env` from `.env.example` and set the authorized test URL and test account.
2. Inspect the target application's login and key workflows.
3. Create or update Page Objects under `pages/`.
4. Add independent tests under `tests/ui/` with descriptive names and meaningful assertions.
5. Use Codegen as a recording aid, not as a substitute for reviewing test quality.
6. Run smoke tests first, then regression and cross-browser tests as appropriate.
7. Review HTML/Allure reports and failure evidence.

## Notes

- This is a starter framework, not a ready-made test suite for every website.
- Tests must assert observed application behavior and expected requirements.
- Keep tests independent; avoid one test creating state required by another.
- Videos and traces can consume disk space; clean generated artifacts periodically.
- Verify dependency and browser compatibility before upgrading pinned versions.