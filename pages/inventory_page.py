from selenium.webdriver.common.by import By
from utils.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    BACKPACK_ADD_BUTTON = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")

    def get_title(self):
        return self.get_text(*self.TITLE)

    def add_backpack_to_cart(self):
        self.click(*self.BACKPACK_ADD_BUTTON)

    def open_cart(self):
        self.click(*self.CART_ICON)

    def get_cart_count(self):
        return self.get_text(*self.CART_BADGE)

    def sort_by_price_low_to_high(self):
        from selenium.webdriver.support.ui import Select
        dropdown = Select(self.find(*self.SORT_DROPDOWN))
        dropdown.select_by_value("lohi")

    def get_all_prices(self):
        elements = self.driver.find_elements(*self.ITEM_PRICES)
        # Parse $29.99 to float 29.99
        return [float(e.text.replace("$", "")) for e in elements]
