from Pages.HomePage import HomePage
from playwright.sync_api import expect
from Pages.TesCasesPage import TestCasesPage

def test_testcases(setup_teardown):
    page = setup_teardown

    h1 = HomePage(page)
    t1 = TestCasesPage(page)
    h1.TestCases.click()
    expect(page).to_have_url('https://automationexercise.com/test_cases')
    expect(t1.TestCaseText).to_have_text('Test Cases')
    