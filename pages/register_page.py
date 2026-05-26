# pages/register_page.py
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class RegisterPage(BasePage):
    URL = 'https://demoqa.com/register'

    # Locators
    FIRSTNAME = (By.ID, 'firstname')
    LASTNAME = (By.ID, 'lastname')
    USERNAME = (By.ID, 'userName')
    PASSWORD = (By.ID, 'password')
    CONFIRM_PASSWORD = (By.ID, 'confirmPassword')
    REGISTER_BTN = (By.ID, 'register')
    SUCCESS_MSG = (By.ID, 'name')
    ERROR_MSG = (By.CSS_SELECTOR, 'p.mb-1')

    def navigate(self):
        self.open(self.URL)

    def fill_form(self, username, email, password, confirm_password):
        self.type(self.FIRSTNAME, 'Test')
        self.type(self.LASTNAME, 'User')
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.type(self.CONFIRM_PASSWORD, confirm_password)

    def submit(self):
        self.click(self.REGISTER_BTN)

    def is_register_successful(self):
        return self.is_visible(self.SUCCESS_MSG)

    def is_register_failed(self):
        return self.is_visible(self.ERROR_MSG)