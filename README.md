# Playwright + Pytest Capstone

Author: Carol Deng

A public QA automation showcase with two suites and 163 tests.

## Projects

- `shopping-testing-project/` — 25 Playwright/Pytest tests for SauceDemo: login, shopping and checkout calculations, cart rules, tax by location, session behavior, multiple tabs, private-mode isolation, and mobile device emulation.
- `ehr-testing-project/` — 138 synthetic-data EHR tests covering HL7/FHIR, patient identity, ICD-10, providers and practices, pharmacy clearinghouse, billing and payments, privacy, audit trail, security, and mobile patient portal behavior. No real PHI is used.

## Run

    pip install -r requirements.txt
    playwright install chromium webkit
    pytest shopping-testing-project/tests/ ehr-testing-project/tests/ -v --html=report.html --self-contained-html

GitHub Actions runs both suites automatically on push and pull request.
