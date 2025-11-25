import pytest
from playwright.sync_api import sync_playwright, Playwright, expect
from Pages.RegistrationPage import RegistrationPage
from Pages.SignupLoginPage import SignupLoginPage
from Pages.HomePage import HomePage
from Pages.DeleteAccountPage import DelAccPage

@pytest.mark.smoke
def test_register_new_user(setup_teardown) -> None:
    page = setup_teardown

    #Object Creation
    r1 = RegistrationPage(page)
    s1 = SignupLoginPage(page)
    h1 = HomePage(page)
    d1 = DelAccPage(page)

    expect(h1.HomeBtn).to_have_text(' Home')
    h1.SignupLoginBtn.click()
    expect(s1.NewUserText).to_be_visible()
    name = 'Velocity'
    email = 'velocity@gmail.com'
    gender = 'male'
    password = 'velocity@123'
    dob=(1987,10,10)
    firstname= 'abc'
    lastname='bca'
    address= 'abd 12' 
    country='India'
    state = 'Telanagana'
    city = 'hyd'
    zipcode = '500230'
    mobilenum = '432663478'

    s1.new_user_signup(name,email)
    expect(r1.EnterAccountInfoText).to_be_visible() 
    expect(r1.AccountName).to_have_value(name)
    expect(r1.AccountEmail).to_have_value(email)


    r1.fill_basic_details(gender, password, dob)
    r1.sign_newsletter()
    r1.fill_address(firstname,lastname,address,country,state,city,zipcode,mobilenum)

    expect(r1.AccCreatedText).to_be_visible()
    r1.ContinueBtn.click()
    expect(h1.LoggedInAsText).to_contain_text(name)
    h1.DeleteAccBtn.click()
    expect(d1.AccDeletedText).to_be_visible()
    r1.ContinueBtn.click()

@pytest.mark.smoke
def test_register_existing_user(setup_teardown) -> None:
    page = setup_teardown

    s1 = SignupLoginPage(page)
    h1 = HomePage(page)

    h1.SignupLoginBtn.click()
    expect(s1.NewUserText).to_be_visible()
    s1.NewUserName.fill('Velocity')
    s1.NewUserEmail.fill('velocity@gmail.com')
    s1.SignUpBtn.click()
    expect(s1.AlreadyExistsError).to_contain_text('already exist!')