from .base_screen import BaseScreen
from appium.webdriver.common.appiumby import AppiumBy

class LoginScreen(BaseScreen):
    USERNAME = (AppiumBy.ACCESSIBILITY_ID, "username")
    PASSWORD = (AppiumBy.ACCESSIBILITY_ID, "password")
    SUBMIT = (AppiumBy.ACCESSIBILITY_ID, "login")

    def login(self, username: str, password: str):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.tap(self.SUBMIT)
