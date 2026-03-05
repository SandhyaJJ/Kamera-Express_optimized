from playwright.sync_api import sync_playwright
import pytest
from config import base_url

@pytest.fixture(scope="session")

def page():
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=False, args=["--start-maximized"])
    context = browser.new_context(no_viewport=True)
    page = context.new_page()
    
    page.goto(base_url)
    page.wait_for_load_state()
    
    yield page
    
    context.close()
    browser.close()
    p.stop()