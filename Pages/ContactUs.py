class ContactUsPage:
    def __init__(self,page):
        self.page = page

        #text locators
        self.GetInTouchTxt = page.locator('//div[@class="col-sm-12"]/h2')
        self.SuccessTxt = page.locator('//div[@class="status alert alert-success"]')

        #Input Fields
        self.cname = page.locator('//input[@data-qa="name"]')
        self.cemail = page.locator('//input[@data-qa="email"]')
        self.csubject = page.locator('//input[@data-qa="subject"]')
        self.cmessage = page.locator('//textarea[@data-qa="message"]')

        #Buttons
        self.c_upload = page.locator('//input[@name="upload_file"]')
        self.csubmit = page.locator('//input[@name="submit"]')