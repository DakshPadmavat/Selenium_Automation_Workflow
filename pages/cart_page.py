from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from utils.base_page import BasePage


class CartPage(BasePage):
    CART_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def get_item_name(self):
        return self.get_text(*self.CART_ITEM_NAME)

    def checkout(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.CHECKOUT_BUTTON))
        self.driver.execute_script("arguments[0].click();", btn)
