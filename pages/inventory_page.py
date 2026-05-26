# pages/inventory_page.py
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import Select

class InventoryPage(BasePage):
    URL = 'https://www.saucedemo.com/inventory.html'

    # Locators
    SORT_DROPDOWN = (By.CLASS_NAME, 'product_sort_container')
    PRODUCT_NAMES = (By.CLASS_NAME, 'inventory_item_name')
    PRODUCT_PRICES = (By.CLASS_NAME, 'inventory_item_price')
    ADD_TO_CART_BTNS = (By.CSS_SELECTOR, '[data-test^=add-to-cart]')
    REMOVE_BTNS = (By.CSS_SELECTOR, '[data-test^=remove]')
    CART_BADGE = (By.CLASS_NAME, 'shopping_cart_badge')
    CART_ICON = (By.CLASS_NAME, 'shopping_cart_link')
    MENU_BTN = (By.ID, 'react-burger-menu-btn')
    LOGOUT_BTN = (By.ID, 'logout_sidebar_link')

    def get_product_count(self):
        return len(self.driver.find_elements(*self.PRODUCT_NAMES))

    def sort_by(self, option):
        """option: 'az', 'za', 'lohi', 'hilo'"""
        Select(self.find(self.SORT_DROPDOWN)).select_by_value(option)

    def get_product_names(self):
        elements = self.driver.find_elements(*self.PRODUCT_NAMES)
        return [el.text for el in elements]

    def get_product_prices(self):
        elements = self.driver.find_elements(*self.PRODUCT_PRICES)
        return [float(el.text.replace('$', '')) for el in elements]

    def add_first_product_to_cart(self):
        self.find_clickable(self.ADD_TO_CART_BTNS).click()

    def add_products_to_cart(self, count):
        btns = self.driver.find_elements(*self.ADD_TO_CART_BTNS)
        for i in range(count):
            btns[i].click()

    def remove_first_product_from_cart(self):
        self.find_clickable(self.REMOVE_BTNS).click()

    def get_cart_count(self):
        try:
            return int(self.get_text(self.CART_BADGE))
        except:
            return 0

    def go_to_cart(self):
        self.click(self.CART_ICON)

    def logout(self):
        self.click(self.MENU_BTN)
        self.click(self.LOGOUT_BTN)