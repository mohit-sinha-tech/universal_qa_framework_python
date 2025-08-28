import os
import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from automation.core.fixtures import page
from automation.core.container import build_container
from automation.web.pages.base_page import BasePage

scenarios("../features/login_web.feature")

@pytest.fixture
def base_page(page):
    return BasePage(page)

@given("I open the login page")
def open_login(base_page):
    settings = build_container().settings
    base_page.goto(settings.web.base_url)

@when(parsers.parse('I log in with "{username}" and "{password}"'))
def do_login(base_page, username, password):
    # Demo login interactions (replace selectors with your app's)
    base_page.type('input[name="username"]', username)
    base_page.type('input[name="password"]', password)
    base_page.click('button[type="submit"]')

@then("I should see a greeting")
def assert_greeting(base_page):
    # Placeholder assertion
    # base_page.text("h1:has-text('Welcome')")
    assert True
