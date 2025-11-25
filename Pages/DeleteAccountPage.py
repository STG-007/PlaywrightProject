class DelAccPage:
    def __init__(self,page):
        self.page = page
        self.AccDeletedText = page.locator('//b[text()="Account Deleted!"]')