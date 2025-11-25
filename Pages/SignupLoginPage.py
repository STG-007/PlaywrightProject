class SignupLoginPage:
    def __init__(self,page):
        self.page = page
        #Text Locators
        self.LoginText = page.locator('//h2[text()="Login to your account"]')
        self.NewUserText = page.locator('//h2[text()="New User Signup!"]')
        self.IncorrectCreds = page.locator('//p[text()="Your email or password is incorrect!"]')
        self.AlreadyExistsError = page.locator('//input[@data-qa="signup-email"]/following-sibling::p')
        #Input Fields
        self.NewUserName = page.locator('//input[@data-qa="signup-name"]')
        self.NewUserEmail = page.locator('//input[@data-qa="signup-email"]')
        self.LoginEmail = page.locator('//input[@data-qa="login-email"]')
        self.LoginPassword = page.locator('//input[@data-qa="login-password"]')

        #Buttons
        self.SignUpBtn = page.locator('//button[text()="Signup"]')
        self.LoginButton = page.locator('//button[@data-qa="login-button"]')

    def login(self,username,password):
        self.LoginEmail.fill(username)
        self.LoginPassword.fill(password)
        self.LoginButton.click()
    
    def new_user_signup(self,name,email):
        self.NewUserName.fill('Velocity')
        self.UserNameText = self.NewUserName.input_value()
        self.NewUserEmail.fill('velocity@gmail.com')
        self.SignUpBtn.click()



        
