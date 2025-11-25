class RegistrationPage:
    def __init__(self,page):
        self.page = page
        self.EnterAccountInfoText = page.locator('//b[text()="Enter Account Information"]')
        self.MaleRadioBtn = page.locator('//input[@id="id_gender1"]')
        self.FemaleRadioBtn = page.locator('//input[@id="id_gender2"]') 
        self.AccountName = page.locator('//input[@id="name"]')
        self.AccountEmail = page.locator('//input[@id="email"]')
        self.AccountPassword = page.locator('//input[@id="password"]')
        self.DayOfBirth = page.locator('//select[@id="days"]')
        self.MonthOfBirth = page.locator('//select[@id="months"]')
        self.YearOfBirth = page.locator('//select[@id="years"]')
        self.NewsLtrChkbox = page.locator('//input[@id="newsletter"]')
        self.OffersChkbox = page.locator('//input[@id="optin"]')
        self.AdressFirstName = page.locator('//input[@id="first_name"]')
        self.AdressLastName = page.locator('//input[@id="last_name"]')
        self.Address = page.locator('//input[@id="address1"]')
        self.Country = page.locator('//select[@id="country"]')
        self.State = page.locator('//input[@id="state"]')
        self.City = page.locator('//input[@id="city"]')
        self.Zipcode = page.locator('//input[@id="zipcode"]')
        self.MobileNumber = page.locator('//input[@id="mobile_number"]')
        self.CreateAccBtn = page.locator('//button[@data-qa="create-account"]')
        self.AccCreatedText = page.locator('//b[text()="Account Created!"]')
        self.ContinueBtn = page.locator('//a[@data-qa="continue-button"]')

    
    def fill_basic_details(self,gender : str, password, dob : tuple[int,int,int]):
        if gender == 'male':
            self.MaleRadioBtn.check()
        else:
            self.FemaleRadioBtn.check()

        year,month,day = dob 
        self.AccountPassword.fill(password)
        self.DayOfBirth.select_option(str(day))
        self.MonthOfBirth.select_option(str(month))
        self.YearOfBirth.select_option(str(year))
        
    def sign_newsletter(self):
        self.NewsLtrChkbox.check()
        self.OffersChkbox.check()
    
    def fill_address(self,firstname,lastname,address,country,state,city,zipcode,mobilenum):
        self.AdressFirstName.fill(firstname)
        self.AdressLastName.fill(lastname)
        self.Address.fill(address)
        self.Country.select_option(country)
        self.State.fill(state)
        self.City.fill(city)
        self.Zipcode.fill(zipcode)
        self.MobileNumber.fill(mobilenum)
        self.CreateAccBtn.click()
    