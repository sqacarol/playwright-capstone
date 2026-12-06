"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_mobile_patient_portal.py
Purpose: Patient portal layout checks on mobile device emulation.
Note: Synthetic data only, no real PHI.
"""
import pytest
from playwright.sync_api import expect


PORTAL_HTML = """
<html><body>
<h1>Patient Portal</h1>
<button>Appointments</button>
<button>Lab Results</button>
<button>Messages</button>
<button>Billing</button>
</body></html>
"""


@pytest.mark.parametrize("device_name", ["iPhone 15", "Pixel 7", "iPad Pro 11"])
def test_portal_on_mobile_devices(playwright, browser, device_name):
    context = browser.new_context(**playwright.devices[device_name])
    page = context.new_page()
    page.set_content(PORTAL_HTML)
    expect(page.get_by_role("heading", name="Patient Portal")).to_be_visible()
    for label in ["Appointments", "Lab Results", "Messages", "Billing"]:
        expect(page.get_by_role("button", name=label)).to_be_visible()
    context.close()
