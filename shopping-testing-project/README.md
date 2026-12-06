# Shopping Testing Project

Author: Carol Deng

Playwright + Pytest showcase suite for SauceDemo. 25 tests.

## Coverage
- test_login_negative.py — wrong username, wrong password, both wrong
- test_shopping_scenarios.py — add/remove items, checkout calculations, cancel, complete order
- test_cart_rules.py — max per item, non-member vs member
- test_tax_by_location.py — sales tax by state/city, Decimal rounding
- test_session_timeout.py — session expiry, cart persistence
- test_multiple_tabs.py — cart sync across tabs
- test_browser_isolation.py — private/incognito isolation
- test_mobile_devices.py — iPhone, iPad, Pixel, Galaxy emulation

## Core framework
- conftest.py — shared fixtures and login state
- pages.py — Page Objects

## Run
pytest shopping-testing-project/tests/ -v --durations=0 --html=report.html --self-contained-html
