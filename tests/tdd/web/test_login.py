import pytest
from automation.core.fixtures import page
from automation.web.pages.base_page import BasePage

@pytest.mark.web
@pytest.mark.smoke
def test_open_home(page):
    bp = BasePage(page)
    bp.goto("https://example.com")
    assert "Example Domain" in page.title()
