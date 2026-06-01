# pages/register_page.py
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class RegisterPage(BasePage):
    URL = "https://demoqa.com/register"

    FIRST_NAME = (By.ID, "firstname")
    LAST_NAME = (By.ID, "lastname")
    USERNAME = (By.ID, "userName")
    PASSWORD = (By.ID, "password")
    REGISTER_BTN = (By.ID, "register")
    PASSWORD_ERROR = (By.ID, "name")

    def navigate(self):
        self.open(self.URL)

    def enter_first_name(self, first_name):
        self.type(self.FIRST_NAME, first_name)

    def enter_last_name(self, last_name):
        self.type(self.LAST_NAME, last_name)

    def enter_username(self, username):
        self.type(self.USERNAME, username)

    def enter_password(self, password):
        self.type(self.PASSWORD, password)

    def click_register(self):
        self.click(self.REGISTER_BTN)

    def is_first_name_invalid(self):
        element = self.find(self.FIRST_NAME)
        return "is-invalid" in element.get_attribute("class")

    def is_last_name_invalid(self):
        element = self.find(self.LAST_NAME)
        return "is-invalid" in element.get_attribute("class")

    def is_username_invalid(self):
        element = self.find(self.USERNAME)
        return "is-invalid" in element.get_attribute("class")

    def is_password_invalid(self):
        element = self.find(self.PASSWORD)
        return "is-invalid" in element.get_attribute("class")

    def get_password_error_message(self):
        return self.get_text(self.PASSWORD_ERROR)   