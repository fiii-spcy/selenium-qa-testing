# pages/dashboard_page.py
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class DashboardPage(BasePage):
    LOGOUT_BTN = (By.CSS_SELECTOR, "a.button.secondary.radius")

    def logout(self):
        self.click(self.LOGOUT_BTN)

    def is_on_dashboard(self):
        return "/secure" in self.get_current_url()