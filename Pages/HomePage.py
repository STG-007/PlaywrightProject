class HomePage:
    def __init__(self,page):
        self.page = page
        
        #Text Locators on HomePage
        self.LoggedInAsText = page.locator('//li/a[text()=" Logged in as "]')
        self.subscriptionTxt = page.locator('//div[@class="single-widget"]/h2')
        
        #Links On HomePage
        self.DeleteAccBtn = page.locator('//a[text()=" Delete Account"]')
        self.SignupLoginBtn = page.locator('//i[@class="fa fa-lock"]/parent::a')
        self.HomeBtn = page.locator('//i[@class="fa fa-home"]/parent::a')
        self.LogOutBtn = page.locator('//a[text()=" Logout"]')
        self.ContactUs = page.locator('//a[text()=" Contact us"]')
        self.TestCases = page.locator('//a[text()=" Test Cases"]')
        self.Products = page.locator('//a[text() =" Products"]')
        self.cart = page.locator('//a[text() =" Cart"]')
        self.subscribeBtn = page.locator('//button[@id="subscribe"]')
        self.SubscribeSuccess = page.locator('//div[@id="success-subscribe"]/div')

        #input boxes
        self.SubMail = page.locator('//input[@id="susbscribe_email"]')