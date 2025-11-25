import pytest
from playwright.sync_api import sync_playwright, Playwright, expect

from Pages.SignupLoginPage import SignupLoginPage
from Pages.HomePage import HomePage

@pytest.mark.smoke
def test_login_with_correct_creds(setup_teardown):
    page = setup_teardown
    #Object Creation
    s1 = SignupLoginPage(page)
    h1 = HomePage(page)
    
    h1.SignupLoginBtn.click()
    expect(s1.LoginText).to_be_visible()
    s1.login('velocity@gmail.com','velocity@123')
    expect(h1.LoggedInAsText).to_be_visible()

@pytest.mark.smoke
def test_login_with_incorrect_creds(setup_teardown):
    page = setup_teardown
    #Object Creation
    s1 = SignupLoginPage(page)
    h1 = HomePage(page)
    h1.SignupLoginBtn.click()
    expect(s1.LoginText).to_be_visible()
    s1.login('Velocity@gmail.com','velocity@123')
    expect(s1.IncorrectCreds).to_be_visible()


