import re
from Pages.HomePage import HomePage
from playwright.sync_api import expect
from Pages.ProductsPage import Products

def test_products(setup_teardown):
    page = setup_teardown

    h1 = HomePage(page)
    p1 = Products(page)
    h1.Products.click()
    expect(p1.allproducts).to_have_text('All Products')
    page.locator(p1.get_product('Fancy Green Top')).click()
    expect(page).to_have_url(re.compile(r'^https://automationexercise.com/product_details/'))
    expect(p1.availability).to_be_visible()
    expect(p1.brand).to_be_visible()
    expect(p1.condition).to_be_visible()

def test_search_product(setup_teardown):
    page = setup_teardown
    h1 = HomePage(page)
    p1 = Products(page)
    h1.Products.click()
    p1.get_results('Dress')

def test_add_to_cart(setup_teardown):
    page = setup_teardown
    h1 = HomePage(page)
    p1 = Products(page)
    h1.Products.click()
    p1.get_prod_to_cart('Blue Top')
    p1.get_prod_to_cart('Winter Top')
    h1.cart.click()
    expect(page.locator('//a[text()="Winter Top"]')).to_be_visible()
    expect(page.locator('//a[text()="Blue Top"]')).to_be_visible()
    page.screenshot(full_page = True)