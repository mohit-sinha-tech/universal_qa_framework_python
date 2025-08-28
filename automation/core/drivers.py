from contextlib import contextmanager
from typing import Iterator, Optional
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page
from appium import webdriver as appium_webdriver
from automation.core.config import WebSettings, MobileSettings

# ---- Web (Playwright) ----
@contextmanager
def web_page(settings: WebSettings) -> Iterator[Page]:
    with sync_playwright() as p:
        browser = getattr(p, settings.browser).launch(headless=settings.headless, slow_mo=settings.slow_mo_ms)
        context = browser.new_context()
        page = context.new_page()
        try:
            yield page
        finally:
            context.close()
            browser.close()

# ---- Mobile (Appium) ----
@contextmanager
def mobile_driver(settings: MobileSettings):
    caps = {
        "platformName": settings.platformName,
        "deviceName": settings.deviceName,
        "appPackage": settings.appPackage,
        "appActivity": settings.appActivity,
        "automationName": settings.automationName,
    }
    driver = appium_webdriver.Remote(settings.server_url, caps)
    try:
        yield driver
    finally:
        driver.quit()
