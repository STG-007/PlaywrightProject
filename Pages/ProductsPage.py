class Products:
    def __init__(self,page):
        self.page = page 

        #text Locators
        self.allproducts = page.locator('//h2[@class="title text-center"]')
        self.availability = page.locator("//p[contains(.,'Availability:')]")
        self.condition = page.locator("//p[contains(.,'Condition:')]")
        self.brand = page.locator("//p[contains(.,'Brand:')]")
        self.productText = page.locator('')
        self.viewproduct = page.locator('//p[text()="Blue Top"]/ancestor::div[@class="single-products"]/following-sibling::div//a[text()="View Product"]')
        self.SearchBtn = page.locator('//button[@id="submit_search"]')
        self.SearchBox = page.locator('//input[@id="search_product"]')
        self.results = page.locator('//div[@class="productinfo text-center"]/p')
        self.ContinueShopping = page.locator('//button[@data-dismiss="modal"]')
        
    def get_product(self,productname):
        return f'//p[text()="{productname}"]/ancestor::div[@class="single-products"]/following-sibling::div//a[text()="View Product"]'
    def get_results(self,searchtext):
            self.SearchBox.fill(searchtext)
            self.SearchBtn.click()

            for i in range(self.results.count()):
                if searchtext in self.results.nth(i).inner_text():
                    print(self.results.nth(i).inner_text())
    def get_prod_to_cart(self,searchtext):
        self.page.locator(f'//p[text()="{searchtext}"]/parent::div//a').first.click()
        self.ContinueShopping.click()

        
    