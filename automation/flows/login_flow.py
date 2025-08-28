from automation.web.pages.login_page import LoginPage

def login_web(page, base_url: str, username: str, password: str):
    lp = LoginPage(page)
    lp.goto(base_url)
    lp.login(username, password)
    # add verification...
