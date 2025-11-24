"""
Main page object for effective-mobile.ru using Playwright
"""
from pages.base_page import BasePage
from playwright.sync_api import Page
import allure


class MainPage(BasePage):
    """Page Object for the main page of effective-mobile.ru"""
    
    # URL
    BASE_URL = "https://effective-mobile.ru"
    
    # Locators - Header
    LOGO = "img[alt*='EM'], img[alt*='Effective Mobile']"
    MAIN_TITLE = "h1"
    APPLY_BUTTON = "button:has-text('Оставить заявку')"
    LEARN_MORE_BUTTON = "button:has-text('Узнать больше')"
    VACANCIES_LINK = "a:has-text('Актуальные вакансии')"
    
    # Locators - About Us section
    ABOUT_SECTION = "h2:has-text('О компании')"
    ABOUT_SECTION_HEADING = "h2:has-text('О компании')"
    FOOTER_ABOUT_LINK = "footer a:has-text('О нас')"
    
    # Locators - Services section
    SERVICES_SECTION = "h2:has-text('Форматы сотрудничества')"
    OUTSTAFF_CARD = "h3:has-text('Аутстафф')"
    EMPLOYMENT_CARD = "h3:has-text('Помощь в трудоустройстве')"
    
    # Locators - Specializations section
    SPECIALIZATIONS_SECTION = "h2:has-text('Кого мы ищем')"
    FOOTER_VACANCIES_LINK = "footer a:has-text('Вакансии')"
    
    # Locators - How it works section
    HOW_IT_WORKS_SECTION = "h2:has-text('Как это работает')"
    
    # Locators - Why choose us section
    WHY_CHOOSE_US_SECTION = "h2:has-text('Почему выбирают нас')"
    
    # Locators - Testimonials section
    TESTIMONIALS_SECTION = "h2:has-text('Отзывы специалистов')"
    FOOTER_TESTIMONIALS_LINK = "footer a:has-text('Отзывы')"
    
    # Locators - Contacts section
    CONTACTS_SECTION = "h2:has-text('Свяжитесь с нами')"
    CONTACT_FORM = "form"
    CONTACT_NAME_FIELD = "input[placeholder='Ваше имя']"
    CONTACT_EMAIL_FIELD = "input[placeholder='your@email.com']"
    CONTACT_PHONE_FIELD = "input[placeholder*='+7']"
    CONTACT_SPECIALIZATION_FIELD = "input[placeholder*='iOS Developer']"
    CONTACT_MESSAGE_FIELD = "textarea[placeholder*='Расскажите']"
    CONTACT_SUBMIT_BUTTON = "button:has-text('Отправить заявку')"
    CONTACT_EMAIL_LINK = "a[href*='mailto:hrdepartment@effmobile.ru']"
    CONTACT_TELEGRAM_LINK = "a[href*='tg://resolve?domain=assistant_em']"
    FOOTER_CONTACTS_LINK = "footer a:has-text('Контакты')"
    
    # Locators - Footer
    FOOTER = "footer"
    FOOTER_COMPANY_SECTION = "footer h4:has-text('Компания')"
    FOOTER_SERVICES_SECTION = "footer h4:has-text('Услуги')"
    FOOTER_EMAIL = "footer a[href*='mailto:hrdepartment@effmobile.ru']"
    FOOTER_TELEGRAM = "footer a[href*='tg://resolve?domain=assistant_em']"
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    @allure.step("Open main page")
    def open(self):
        """Open the main page"""
        super().open(self.BASE_URL)
    
    def navigate_to_section(self, section_name: str):
        """Navigate to a section by clicking footer link"""
        with allure.step(f"Navigate to section: {section_name}"):
            section_map = {
                "about": self.FOOTER_ABOUT_LINK,
                "contacts": self.FOOTER_CONTACTS_LINK,
                "vacancies": self.FOOTER_VACANCIES_LINK,
                "testimonials": self.FOOTER_TESTIMONIALS_LINK
            }
            
            if section_name.lower() in section_map:
                self.scroll_to_element(section_map[section_name.lower()])
                self.click(section_map[section_name.lower()])
                # Wait for navigation to complete
                self.page.wait_for_load_state("networkidle", timeout=5000)
            else:
                raise ValueError(f"Unknown section: {section_name}")
    
    @allure.step("Check About Us section is visible")
    def is_about_section_visible(self) -> bool:
        """Check if About Us section is visible"""
        return self.is_visible(self.ABOUT_SECTION)
    
    @allure.step("Check Contacts section is visible")
    def is_contacts_section_visible(self) -> bool:
        """Check if Contacts section is visible"""
        return self.is_visible(self.CONTACTS_SECTION)
    
    @allure.step("Check Testimonials section is visible")
    def is_testimonials_section_visible(self) -> bool:
        """Check if Testimonials section is visible"""
        return self.is_visible(self.TESTIMONIALS_SECTION)
    
    @allure.step("Check Vacancies section is visible")
    def is_vacancies_section_visible(self) -> bool:
        """Check if Vacancies section is visible"""
        return self.is_visible(self.SPECIALIZATIONS_SECTION)
    
    @allure.step("Check Services section is visible")
    def is_services_section_visible(self) -> bool:
        """Check if Services section is visible"""
        return self.is_visible(self.SERVICES_SECTION)
    
    @allure.step("Get URL hash/fragment")
    def get_url_hash(self) -> str:
        """Get URL hash/fragment"""
        url = self.get_current_url()
        return url.split("#")[1] if "#" in url else ""
    
    def verify_section_navigation(self, section_name: str) -> bool:
        """Verify that navigation to section was successful"""
        with allure.step(f"Verify navigation to section: {section_name}"):
            section_checks = {
                "about": (self.is_about_section_visible, "#about"),
                "contacts": (self.is_contacts_section_visible, "#contact"),
                "vacancies": (self.is_vacancies_section_visible, "#specializations"),
                "testimonials": (self.is_testimonials_section_visible, "#testimonials")
            }
            
            if section_name.lower() not in section_checks:
                return False
            
            check_func, expected_hash = section_checks[section_name.lower()]
            
            # Check if section is visible
            is_visible = check_func()
            
            # Check URL hash (if present)
            url_hash = self.get_url_hash()
            hash_match = expected_hash in url_hash or url_hash == expected_hash.replace("#", "")
            
            return is_visible or hash_match
