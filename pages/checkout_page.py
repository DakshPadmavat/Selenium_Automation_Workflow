from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from utils.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    COMPLETE_HEADER = (By.CSS_SELECTOR, "h2.complete-header")

    def fill_information(self, first_name, last_name, postal_code):
        self.wait_for_url("checkout-step-one")
        self.type(*self.FIRST_NAME, text=first_name)
        self.type(*self.LAST_NAME, text=last_name)
        self.type(*self.POSTAL_CODE, text=postal_code)
        # Force JS click as standard click can be flaky in some environments
        btn = self.wait.until(EC.element_to_be_clickable(self.CONTINUE_BUTTON))
        self.driver.execute_script("arguments[0].click();", btn)

    def finish_checkout(self):
        self.wait_for_url("checkout-step-two")
        # Force JS click
        btn = self.wait.until(EC.element_to_be_clickable(self.FINISH_BUTTON))
        self.driver.execute_script("arguments[0].click();", btn)

    def get_success_message(self):
        self.wait_for_url("checkout-complete")
        return self.get_text(*self.COMPLETE_HEADER)
