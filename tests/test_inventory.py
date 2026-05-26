import allure
from pages.saucedemo_login_page import SauceDemoLoginPage
from pages.inventory_page import InventoryPage

@allure.feature('Produk')
@allure.story('Inventory SauceDemo')
class TestInventory:

    @allure.title('TC-EC-004: Verifikasi jumlah produk yang tampil (6 item)')
    @allure.severity('minor')
    def test_product_count(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login('standard_user', 'secret_sauce')
        inv = InventoryPage(driver)
        assert inv.get_product_count() == 6, 'Jumlah produk harus 6'

    @allure.title('TC-EC-005: Urutkan produk dari harga terendah ke tertinggi')
    @allure.severity('minor')
    def test_sort_price_low_to_high(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login('standard_user', 'secret_sauce')
        inv = InventoryPage(driver)
        inv.sort_by('lohi')
        prices = inv.get_product_prices()
        assert prices == sorted(prices), \
            'Harga harus urut dari terendah ke tertinggi'