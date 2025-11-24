"""
Base Page class for Page Object pattern with Playwright
"""
from playwright.sync_api import Page
import allure


class BasePage:
    """Base class for all page objects"""
    
    def __init__(self, page: Page):
        self.page = page
        self.timeout = 10000  # 10 seconds
    
    def open(self, url: str):
        """Open a URL"""
        with allure.step(f"Open URL: {url}"):
            self.page.goto(url, wait_until="networkidle")
    
    def click(self, selector: str):
        """Click on element"""
        with allure.step(f"Click element: {selector}"):
            self.page.click(selector, timeout=self.timeout)
    
    def get_text(self, selector: str) -> str:
        """Get text from element"""
        with allure.step(f"Get text from element: {selector}"):
            return self.page.locator(selector).text_content(timeout=self.timeout) or ""
    
    def is_visible(self, selector: str) -> bool:
        """Check if element is visible"""
        with allure.step(f"Check if element is visible: {selector}"):
            try:
                self.page.locator(selector).wait_for(state="visible", timeout=self.timeout)
                return True
            except Exception:
                return False
    
    def get_current_url(self) -> str:
        """Get current page URL"""
        with allure.step("Get current URL"):
            return self.page.url
    
    def get_page_title(self) -> str:
        """Get page title"""
        with allure.step("Get page title"):
            return self.page.title()
    
    def scroll_to_element(self, selector: str):
        """Scroll to element"""
        with allure.step(f"Scroll to element: {selector}"):
            self.page.locator(selector).scroll_into_view_if_needed()
    
    def wait_for_element(self, selector: str):
        """Wait for element to be visible"""
        with allure.step(f"Wait for element: {selector}"):
            self.page.locator(selector).wait_for(state="visible", timeout=self.timeout)
    
    def get_attribute(self, selector: str, attr: str) -> str:
        """Get attribute value from element"""
        with allure.step(f"Get attribute {attr} from element: {selector}"):
            return self.page.locator(selector).get_attribute(attr, timeout=self.timeout) or ""
    
    @allure.step("Take screenshot")
    def take_screenshot(self, path: str = None):
        """Take screenshot"""
        screenshot = self.page.screenshot(path=path, full_page=True)
        if screenshot and path is None:
            allure.attach(
                screenshot,
                name="screenshot",
                attachment_type=allure.attachment_type.PNG
            )
        return screenshot
