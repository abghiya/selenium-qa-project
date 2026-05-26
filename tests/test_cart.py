import allure
from pages.saucedemo_login_page import SauceDemoLoginPage
from pages.inventory_page import InventoryPage

@allure.feature('Cart')
@allure.story('Cart SauceDemo')
class TestCart:

    @allure.title('TC-EC-006: Tambah 1 produk ke cart, verifikasi badge cart = 1')
    @allure.severity('critical')
    def test_add_one_product(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login('standard_user', 'secret_sauce')
        inv = InventoryPage(driver)
        inv.add_first_product_to_cart()
        assert inv.get_cart_count() == 1, \
            'Badge cart harus = 1 setelah tambah 1 produk'

    @allure.title('TC-EC-007: Tambah 3 produk, hapus 1, verifikasi badge cart = 2')
    @allure.severity('normal')
    def test_add_three_remove_one(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login('standard_user', 'secret_sauce')
        inv = InventoryPage(driver)
        inv.add_products_to_cart(3)
        assert inv.get_cart_count() == 3, \
            'Badge cart harus = 3 setelah tambah 3 produk'
        inv.remove_first_product_from_cart()
        assert inv.get_cart_count() == 2, \
            'Badge cart harus = 2 setelah hapus 1 produk'