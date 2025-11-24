"""
Pytest configuration and fixtures for Playwright
"""
import pytest
from playwright.sync_api import Page
from pages.main_page import MainPage
import allure


@pytest.fixture(scope="function")
def page(browser) -> Page:
    """Create a new page for each test"""
    context = browser.new_context(
        viewport={"width": 1920, "height": 1080},
        locale="ru"
    )
    page = context.new_page()
    
    yield page
    
    # Cleanup
    context.close()


@pytest.fixture(scope="function")
def main_page(page: Page) -> MainPage:
    """Create MainPage instance"""
    return MainPage(page)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to take screenshot on test failure"""
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:
        if "page" in item.fixturenames:
            page = item.funcargs.get("page")
            if page:
                try:
                    screenshot = page.screenshot(full_page=True)
                    allure.attach(
                        screenshot,
                        name="screenshot",
                        attachment_type=allure.attachment_type.PNG
                    )
                except Exception as e:
                    print(f"Failed to take screenshot: {e}")
