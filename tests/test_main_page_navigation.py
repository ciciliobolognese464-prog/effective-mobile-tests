"""
Navigation tests for effective-mobile.ru main page
"""
import pytest
import allure
from pages.main_page import MainPage
from playwright.sync_api import Page


@allure.feature("Main Page Navigation")
@allure.story("Navigation through main page sections")
class TestMainPageNavigation:
    """Test cases for main page navigation"""
    
    @allure.title("Test main page loads correctly")
    def test_main_page_loads(self, main_page: MainPage):
        """Test that main page loads with correct URL and title"""
        main_page.open()
        
        current_url = main_page.get_current_url()
        assert "effective-mobile.ru" in current_url, \
            f"Main page URL should contain 'effective-mobile.ru', got: {current_url}"
        
        title = main_page.get_page_title()
        assert title, "Main page should have a title"
        assert "Effective Mobile" in title, \
            f"Main page title should contain 'Effective Mobile', got: {title}"
    
    @allure.title("Test main page elements are visible")
    def test_main_page_elements_visible(self, main_page: MainPage):
        """Test that main page elements are visible"""
        main_page.open()
        
        assert main_page.is_visible(main_page.MAIN_TITLE), "Main title should be visible"
        assert main_page.is_visible(main_page.APPLY_BUTTON), "Apply button should be visible"
        assert main_page.is_visible(main_page.FOOTER), "Footer should be visible"
    
    @pytest.mark.parametrize("section_name,section_heading", [
        ("about", "О компании"),
        ("contacts", "Свяжитесь с нами"),
        ("vacancies", "Кого мы ищем"),
        ("testimonials", "Отзывы специалистов"),
        ("services", "Форматы сотрудничества"),
    ])
    @allure.title("Test section '{section_name}' is visible on main page")
    def test_sections_visible_on_main_page(self, main_page: MainPage, section_name: str, section_heading: str):
        """Test that all main sections are visible on the main page"""
        main_page.open()
        
        section_map = {
            "about": main_page.ABOUT_SECTION,
            "contacts": main_page.CONTACTS_SECTION,
            "vacancies": main_page.SPECIALIZATIONS_SECTION,
            "testimonials": main_page.TESTIMONIALS_SECTION,
            "services": main_page.SERVICES_SECTION,
        }
        
        assert main_page.is_visible(section_map[section_name]), \
            f"Section '{section_heading}' should be visible on main page"
    
    @pytest.mark.parametrize("section_name,expected_hash", [
        ("about", "#about"),
        ("contacts", "#contact"),
        ("vacancies", "#specializations"),
        ("testimonials", "#testimonials"),
    ])
    @allure.title("Test navigation to section '{section_name}' via footer link")
    def test_navigate_to_section_via_footer(self, main_page: MainPage, section_name: str, expected_hash: str):
        """Test navigation to sections via footer links"""
        main_page.open()
        
        # Navigate to section
        main_page.navigate_to_section(section_name)
        
        # Verify navigation was successful
        assert main_page.verify_section_navigation(section_name), \
            f"Navigation to '{section_name}' section should be successful"
    
    @pytest.mark.parametrize("link_selector,expected_section", [
        ("footer a:has-text('О нас')", "about"),
        ("footer a:has-text('Контакты')", "contacts"),
        ("footer a:has-text('Вакансии')", "vacancies"),
        ("footer a:has-text('Отзывы')", "testimonials"),
    ])
    @allure.title("Test footer link '{link_selector}' navigation")
    def test_footer_link_navigation(self, main_page: MainPage, link_selector: str, expected_section: str):
        """Test that footer links navigate to correct sections"""
        main_page.open()
        
        # Scroll to footer and click link
        main_page.scroll_to_element(link_selector)
        main_page.click(link_selector)
        
        # Wait for navigation to complete
        main_page.page.wait_for_load_state("networkidle", timeout=5000)
        
        # Verify section is visible or URL hash matches
        assert main_page.verify_section_navigation(expected_section), \
            f"Footer link '{link_selector}' should navigate to '{expected_section}' section"
    
    @allure.title("Test About Us section navigation")
    def test_about_us_navigation(self, main_page: MainPage):
        """Test navigation to About Us section"""
        main_page.open()
        
        # Click footer About Us link
        main_page.navigate_to_section("about")
        
        # Verify About Us section is visible
        assert main_page.is_about_section_visible(), \
            "About Us section should be visible after navigation"
    
    @allure.title("Test Contacts section navigation")
    def test_contacts_navigation(self, main_page: MainPage):
        """Test navigation to Contacts section"""
        main_page.open()
        
        # Click footer Contacts link
        main_page.navigate_to_section("contacts")
        
        # Verify Contacts section is visible
        assert main_page.is_contacts_section_visible(), \
            "Contacts section should be visible after navigation"
        
        # Verify contact form is present
        assert main_page.is_visible(main_page.CONTACT_FORM), \
            "Contact form should be visible in Contacts section"
    
    @allure.title("Test Vacancies section navigation")
    def test_vacancies_navigation(self, main_page: MainPage):
        """Test navigation to Vacancies section"""
        main_page.open()
        
        # Click footer Vacancies link
        main_page.navigate_to_section("vacancies")
        
        # Verify Vacancies section is visible
        assert main_page.is_vacancies_section_visible(), \
            "Vacancies section should be visible after navigation"
    
    @allure.title("Test Testimonials section navigation")
    def test_testimonials_navigation(self, main_page: MainPage):
        """Test navigation to Testimonials section"""
        main_page.open()
        
        # Click footer Testimonials link
        main_page.navigate_to_section("testimonials")
        
        # Verify Testimonials section is visible
        assert main_page.is_testimonials_section_visible(), \
            "Testimonials section should be visible after navigation"
    
    @allure.title("Test all navigation links are present in footer")
    def test_footer_navigation_links_present(self, main_page: MainPage):
        """Test that all navigation links are present in footer"""
        main_page.open()
        
        footer_links = [
            main_page.FOOTER_ABOUT_LINK,
            main_page.FOOTER_CONTACTS_LINK,
            main_page.FOOTER_VACANCIES_LINK,
            main_page.FOOTER_TESTIMONIALS_LINK,
        ]
        
        for link in footer_links:
            assert main_page.is_visible(link), \
                f"Footer link '{link}' should be present and visible"

