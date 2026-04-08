from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


class TestCheckoutFlow:
    def test_complete_checkout(self, driver):
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)
        cart_page = CartPage(driver)
        checkout_page = CheckoutPage(driver)

        login_page.load()
        login_page.login("standard_user", "secret_sauce")

        assert inventory_page.get_title() == "Products"

        inventory_page.add_backpack_to_cart()
        assert inventory_page.get_cart_count() == "1"

        inventory_page.open_cart()
        assert cart_page.get_item_name() == "Sauce Labs Backpack"

        cart_page.checkout()
        checkout_page.fill_information("Daksh", "Padmavat", "411033")
        checkout_page.finish_checkout()

        assert checkout_page.get_success_message() == "Thank you for your order!"
