from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


class TestInventory:
    def test_sort_low_to_high(self, driver):
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)

        login_page.load()
        login_page.login("standard_user", "secret_sauce")

        inventory_page.sort_by_price_low_to_high()
        prices = inventory_page.get_all_prices()
        
        # Verify prices are sorted
        assert prices == sorted(prices), f"Prices not sorted correctly: {prices}"
