import allure
from pages.saucedemo_login_page import SauceDemoLoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage

@allure.feature('E-Commerce Flow')
@allure.story('End-to-End Purchase')
class TestE2ECheckout:

    @allure.title('TC-EC-011: User dapat logout setelah login berhasil')
    @allure.severity('minor')
    def test_logout(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login('standard_user', 'secret_sauce')
        assert login.is_login_successful(), 'Login harus berhasil dulu'
        inv = InventoryPage(driver)
        inv.logout()
        assert 'saucedemo.com' in login.get_current_url(), \
            'Setelah logout harus kembali ke halaman login'

    @allure.title('TC-EC-012: Alur Penuh Login→Cart→Checkout→Logout')
    @allure.severity('critical')
    def test_full_purchase_flow(self, driver):
        with allure.step('1. Login sebagai standard_user'):
            login = SauceDemoLoginPage(driver)
            login.login('standard_user', 'secret_sauce')
            assert login.is_login_successful()

        with allure.step('2. Tambahkan produk pertama ke cart'):
            inv = InventoryPage(driver)
            inv.add_first_product_to_cart()
            assert inv.get_cart_count() == 1

        with allure.step('3. Proses checkout'):
            inv.go_to_cart()
            driver.find_element('id', 'checkout').click()
            checkout = CheckoutPage(driver)
            checkout.fill_info('Budi', 'Santoso', '40123')
            checkout.continue_checkout()
            checkout.finish_checkout()

        with allure.step('4. Verifikasi order berhasil'):
            assert checkout.is_order_confirmed(), 'Order harus terkonfirmasi'
            allure.attach(
                driver.get_screenshot_as_png(),
                name='order_confirmed',
                attachment_type=allure.attachment_type.PNG
            )

        with allure.step('5. Logout'):
            driver.find_element('id', 'back-to-products').click()
            inv.logout()
            assert 'saucedemo.com' in login.get_current_url()