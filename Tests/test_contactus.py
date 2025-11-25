import pytest
from playwright.sync_api import sync_playwright, Playwright, expect

from Pages.ContactUs import ContactUsPage
from Pages.SignupLoginPage import SignupLoginPage
from Pages.HomePage import HomePage


def test_contact_us(setup_teardown):
    page = setup_teardown

    #Object Creation
    s1 = SignupLoginPage(page)
    h1 = HomePage(page)
    c1 = ContactUsPage(page)

    h1.ContactUs.click()
    expect(c1.GetInTouchTxt).to_contain_text('Contact Us')

    page.on('dialog', lambda d:d.accept())
    c1.cname.fill('Velocity')
    c1.cemail.fill('velocity@gmail.com')
    c1.csubject.fill('Testing the page')
    c1.cmessage.fill('Testing the page')
    c1.c_upload.set_input_files('./Files/Uploadme.txt')
    c1.csubmit.click()
    expect(c1.SuccessTxt).to_contain_text('Success! ')
    h1.HomeBtn.click()
    expect(page).to_have_url('https://automationexercise.com/')