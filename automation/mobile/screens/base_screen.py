class BaseScreen:
    def __init__(self, driver):
        self.driver = driver

    def tap(self, locator):
        self.driver.find_element(*locator).click()

    def type(self, locator, text: str):
        el = self.driver.find_element(*locator)
        el.clear()
        el.send_keys(text)
