from .base_page import BasePage

class LoginPage(BasePage):
    USERNAME = 'input[name="username"], #username, input#user'
    PASSWORD = 'input[name="password"], #password, input#pass'
    SUBMIT = 'button[type="submit"], button:has-text("Sign in"), button:has-text("Log in")'

    def login(self, username: str, password: str):
        # Try the common selectors; in real projects, use more stable locators / data-testid
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.SUBMIT)
