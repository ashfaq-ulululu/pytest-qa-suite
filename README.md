# Playwright + Pytest E2E & API QA Automation Suite

[![QA Automation Suite](https://github.com/ashfaq-ulululu/playwright-pytest-qa-suite/actions/workflows/qa-tests.yml/badge.svg)](https://github.com/ashfaq-ulululu/playwright-pytest-qa-suite/actions/workflows/qa-tests.yml)

A production-structured QA automation framework built with **Python**, **Playwright**, **Pytest**, and **HTTPX**, implementing the **Page Object Model (POM)** for browser UI testing alongside REST API contract tests and GitHub Actions CI reporting.

## Key Features

- **Page Object Model (POM):** Clean separation of selectors and page actions (`pages/`) from test assertions (`tests/ui/`).
- **UI + API Coverage in One Suite:** End-to-end e-commerce flows (login, sorting, cart, checkout validation) plus REST API contract & negative tests (`tests/api/`).
- **Automatic Failure Artifacts:** Captures full-page screenshots automatically whenever a UI test fails (`tests/conftest.py`).
- **Self-Contained HTML Reports:** Generates `reports/report.html` on every run via `pytest-html`.
- **CI/CD Ready:** GitHub Actions workflow runs headless Chromium on push/PR and uploads HTML reports and failure screenshots as workflow artifacts.

## Project Structure

```text
playwright-pytest-qa-suite/
├── .github/workflows/qa-tests.yml   # GitHub Actions CI pipeline
├── config/settings.py               # Environment-driven configuration
├── pages/                           # Page Object Model classes
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── utils/api_client.py              # Reusable HTTPX API client
├── tests/
│   ├── conftest.py                  # Fixtures & failure screenshot hook
│   ├── ui/                          # Playwright E2E browser tests
│   └── api/                         # REST API schema & status tests
├── pytest.ini
└── requirements.txt
```

## Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
```

### Run Tests

```bash
# Run full suite (UI + API)
pytest

# Run only smoke tests
pytest -m smoke

# Run only UI tests with visible browser
pytest -m ui --headed

# Run only API contract tests
pytest -m api
```

After running, open `reports/report.html` in your browser to inspect the test report.

## Demo

> **Tip before publishing:** Record a 30-second screen capture of `pytest -m ui --headed` and the generated `reports/report.html`, save it as `docs/demo.gif`, and embed it here!
