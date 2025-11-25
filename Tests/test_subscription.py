from playwright.sync_api import expect
from Pages.HomePage import HomePage
from playwright.sync_api import expect
from Pages.ProductsPage import Products

def test_subscription(setup_teardown):
    page = setup_teardown

    h1 = HomePage(page)
    p1 = Products(page)

    expect(h1.subscriptionTxt).to_be_visible()
    h1.SubMail.fill('velocity@gmail.com')
    h1.subscribeBtn.click()
    expect(h1.SubscribeSuccess).to_contain_text('You have been successfully subscribed!')