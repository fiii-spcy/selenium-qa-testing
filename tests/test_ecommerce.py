# tests/test_ecommerce.py
import allure

from pages.saucedemo_login_page import SauceDemoLoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@allure.feature("E-Commerce Flow")
class TestECommerceFlow:
    def test_tc_ec_001_login_valid(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login("standard_user", "secret_sauce")

        inventory = InventoryPage(driver)

        assert inventory.is_on_inventory_page(), "User harus masuk ke halaman inventory"

    def test_tc_ec_002_login_locked_user(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login("locked_out_user", "secret_sauce")

        assert login.is_login_failed(), "Locked user harus gagal login"
        assert "locked out" in login.get_error_message().lower()

    def test_tc_ec_003_login_invalid_credentials(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login("wrong_user", "wrong_password")

        assert login.is_login_failed(), "Login dengan kredensial invalid harus gagal"

    def test_tc_ec_004_verify_product_count(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login("standard_user", "secret_sauce")

        inventory = InventoryPage(driver)

        assert inventory.get_product_count() == 6, "Jumlah produk harus 6 item"

    def test_tc_ec_005_sort_price_low_to_high(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login("standard_user", "secret_sauce")

        inventory = InventoryPage(driver)
        inventory.sort_by("lohi")

        prices = inventory.get_prices()

        assert prices == sorted(prices), "Produk harus urut dari harga terendah ke tertinggi"

    def test_tc_ec_006_add_one_product_to_cart(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login("standard_user", "secret_sauce")

        inventory = InventoryPage(driver)
        inventory.add_first_product_to_cart()

        assert inventory.get_cart_count() == 1, "Badge cart harus bernilai 1"

    def test_tc_ec_007_add_three_remove_one_product(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login("standard_user", "secret_sauce")

        inventory = InventoryPage(driver)
        inventory.add_products_to_cart(3)
        inventory.remove_first_product_from_cart()

        assert inventory.get_cart_count() == 2, "Badge cart harus bernilai 2"

    def test_tc_ec_008_checkout_success(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login("standard_user", "secret_sauce")

        inventory = InventoryPage(driver)
        inventory.add_first_product_to_cart()
        inventory.go_to_cart()

        cart = CartPage(driver)
        cart.click_checkout()

        checkout = CheckoutPage(driver)
        checkout.fill_info("Budi", "Santoso", "40123")
        checkout.continue_checkout()
        checkout.finish_checkout()

        assert checkout.is_order_confirmed(), "Checkout harus berhasil"

    def test_tc_ec_009_checkout_failed_empty_first_name(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login("standard_user", "secret_sauce")

        inventory = InventoryPage(driver)
        inventory.add_first_product_to_cart()
        inventory.go_to_cart()

        cart = CartPage(driver)
        cart.click_checkout()

        checkout = CheckoutPage(driver)
        checkout.fill_info("", "Santoso", "40123")
        checkout.continue_checkout()

        assert "First Name is required" in checkout.get_error_message()

    def test_tc_ec_010_verify_total_price_displayed(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login("standard_user", "secret_sauce")

        inventory = InventoryPage(driver)
        inventory.add_first_product_to_cart()
        inventory.go_to_cart()

        cart = CartPage(driver)
        cart.click_checkout()

        checkout = CheckoutPage(driver)
        checkout.fill_info("Budi", "Santoso", "40123")
        checkout.continue_checkout()

        assert "Total" in checkout.get_total_text(), "Total harga harus tampil"

    def test_tc_ec_011_logout_after_login(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login("standard_user", "secret_sauce")

        inventory = InventoryPage(driver)
        inventory.logout()

        assert "saucedemo.com" in login.get_current_url(), "User kembali ke halaman login"

    def test_tc_ec_012_full_purchase_flow(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login("standard_user", "secret_sauce")

        inventory = InventoryPage(driver)
        inventory.add_first_product_to_cart()
        assert inventory.get_cart_count() == 1

        inventory.go_to_cart()

        cart = CartPage(driver)
        cart.click_checkout()

        checkout = CheckoutPage(driver)
        checkout.fill_info("Budi", "Santoso", "40123")
        checkout.continue_checkout()
        checkout.finish_checkout()

        assert checkout.is_order_confirmed(), "Order harus berhasil terkonfirmasi"