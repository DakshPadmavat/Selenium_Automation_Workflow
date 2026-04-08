import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


class TestLogin:
    def test_valid_login(self, driver):
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)

        login_page.load()
        login_page.login("standard_user", "secret_sauce")

        assert inventory_page.get_title() == "Products"

    def test_locked_out_user_login(self, driver):
        login_page = LoginPage(driver)

        login_page.load()
        login_page.login("locked_out_user", "secret_sauce")

        assert "locked out" in login_page.get_error_message().lower()

    @pytest.mark.parametrize(
        "username,password,expected",
        [
            ("standard_user", "secret_sauce", True),
            ("locked_out_user", "secret_sauce", False),
        ]
    )
    def test_multiple_logins(self, driver, username, password, expected):
        page = LoginPage(driver)
        page.load()
        page.login(username, password)

        if expected:
            assert "inventory" in driver.current_url
        else:
            assert "error" in page.get_error_message().lower() or "locked out" in page.get_error_message().lower()
