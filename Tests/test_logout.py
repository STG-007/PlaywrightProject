from playwright.sync_api import expect
from Pages.SignupLoginPage import SignupLoginPage
from Pages.HomePage import HomePage

def test_logout(setup_teardown):
    page = setup_teardown
    #Object Creation
    s1 = SignupLoginPage(page)
    h1 = HomePage(page)
    
    h1.SignupLoginBtn.click()
    expect(s1.LoginText).to_be_visible()
    s1.login('velocity@gmail.com','velocity@123')
    expect(h1.LoggedInAsText).to_be_visible()
    h1.LogOutBtn.click()
    expect(page).to_have_url('https://automationexercise.com/login')