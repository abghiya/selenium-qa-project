import allure
from pages.saucedemo_login_page import SauceDemoLoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage

@allure.feature('Checkout')
@allure.story('Checkout SauceDemo')
class TestCheckout:

    def setup_cart(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login('standard_user', 'secret_sauce')
        inv = InventoryPage(driver)
        inv.add_first_product_to_cart()
        inv.go_to_cart()
        driver.find_element('id', 'checkout').click()
        return CheckoutPage(driver)

    @allure.title('TC-EC-008: Checkout berhasil dengan data lengkap')
    @allure.severity('critical')
    def test_checkout_success(self, driver):
        checkout = self.setup_cart(driver)
        checkout.fill_info('Budi', 'Santoso', '40123')
        checkout.continue_checkout()
        checkout.finish_checkout()
        assert checkout.is_order_confirmed(), 'Order harus terkonfirmasi'

    @allure.title('TC-EC-009: Checkout gagal: field nama kosong')
    @allure.severity('normal')
    def test_checkout_empty_firstname(self, driver):
        checkout = self.setup_cart(driver)
        checkout.fill_info('', 'Santoso', '40123')
        checkout.continue_checkout()
        assert checkout.is_error_visible(), \
            'Harus muncul error saat nama kosong'

    @allure.title('TC-EC-010: Verifikasi total harga di confirmation page')
    @allure.severity('normal')
    def test_checkout_total_price(self, driver):
        checkout = self.setup_cart(driver)
        checkout.fill_info('Budi', 'Santoso', '40123')
        checkout.continue_checkout()
        total = checkout.get_total_price()
        assert 'Total' in total, \
            'Harus muncul total harga di halaman konfirmasi'