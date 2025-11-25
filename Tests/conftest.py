import pytest

@pytest.fixture
def setup_teardown(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto('https://automationexercise.com/')
    yield page
