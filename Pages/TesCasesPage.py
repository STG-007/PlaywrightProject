class TestCasesPage:
    def __init__(self,page):
        self.page = page
        self.TestCaseText = page.locator('//div[@class="col-sm-9 col-sm-offset-1"]/h2')