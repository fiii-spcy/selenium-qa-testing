# pages/checkout_page.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")

    CONTINUE_BTN = (By.ID, "continue")
    FINISH_BTN = (By.ID, "finish")

    SUCCESS_MSG = (By.CLASS_NAME, "complete-header")
    ERROR_MSG = (By.CSS_SELECTOR, "[data-test='error']")
    TOTAL_LABEL = (By.CLASS_NAME, "summary_total_label")

    def wait_until_step_one_opened(self):
        self.wait.until(EC.url_contains("checkout-step-one"))
        self.wait.until(EC.visibility_of_element_located(self.FIRST_NAME))
        self.wait.until(EC.visibility_of_element_located(self.LAST_NAME))
        self.wait.until(EC.visibility_of_element_located(self.POSTAL_CODE))

    def wait_until_step_two_opened(self):
        self.wait.until(EC.url_contains("checkout-step-two"))
        self.wait.until(EC.visibility_of_element_located(self.TOTAL_LABEL))

    def set_react_input_value(self, locator, value):
        element = self.find_visible(locator)

        self.driver.execute_script(
            """
            const element = arguments[0];
            const value = arguments[1];

            const nativeInputValueSetter =
                Object.getOwnPropertyDescriptor(
                    window.HTMLInputElement.prototype,
                    'value'
                ).set;

            nativeInputValueSetter.call(element, value);

            element.dispatchEvent(new Event('input', { bubbles: true }));
            element.dispatchEvent(new Event('change', { bubbles: true }));
            """,
            element,
            value
        )

    def fill_info(self, first_name, last_name, postal_code):
        self.wait_until_step_one_opened()

        self.set_react_input_value(self.FIRST_NAME, first_name)
        self.set_react_input_value(self.LAST_NAME, last_name)
        self.set_react_input_value(self.POSTAL_CODE, postal_code)

    def continue_checkout(self):
        self.wait_until_step_one_opened()
        self.js_click(self.CONTINUE_BTN)

        try:
            self.wait.until(
                EC.any_of(
                    EC.url_contains("checkout-step-two"),
                    EC.visibility_of_element_located(self.ERROR_MSG)
                )
            )
        except TimeoutException:
            raise AssertionError(
                f"Checkout tidak memberi respons setelah klik Continue. "
                f"URL saat ini: {self.get_current_url()}"
            )

    def finish_checkout(self):
        self.wait_until_step_two_opened()
        self.js_click(self.FINISH_BTN)
        self.wait.until(EC.url_contains("checkout-complete"))

    def is_order_confirmed(self):
        return self.is_visible(self.SUCCESS_MSG)

    def get_success_message(self):
        return self.get_text(self.SUCCESS_MSG)

    def get_error_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MSG)
        ).text

    def get_total_text(self):
        self.wait_until_step_two_opened()
        return self.get_text(self.TOTAL_LABEL)