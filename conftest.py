import os
import requests 
from datetime import datetime
from pathlib import Path
import pytest
from playwright.sync_api import Page

SCREENSHOTS_DIR = Path("screenshots")

@pytest.fixture
def page(browser, request):
    page = browser.new_page()

    yield page

    if request.node.rep_call.failed:
        page.screenshot(path=f"screenshots/{request.node.name}.png")
    page.close()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
