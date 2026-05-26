import pytest
import csv
import os
import allure
from pages.saucedemo_login_page import SauceDemoLoginPage

def load_csv(filename):
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    filepath = os.path.join(base_dir, 'data', filename)
    with open(filepath, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return [row for row in reader]

@allure.feature('Authentication')
@allure.story('Login SauceDemo')
class TestSauceDemoLogin:

    @allure.title('TC-EC-001: Login dengan user valid')
    @allure.severity('critical')
    def test_login_valid(self, driver):
        page = SauceDemoLoginPage(driver)
        page.login('standard_user', 'secret_sauce')
        assert page.is_login_successful(), 'Login valid harus berhasil'

    @allure.title('TC-EC-002: Login dengan user yang dikunci')
    @allure.severity('normal')
    def test_login_locked_user(self, driver):
        page = SauceDemoLoginPage(driver)
        page.login('locked_out_user', 'secret_sauce')
        assert page.is_login_failed(), 'Login locked user harus gagal'

    @allure.title('TC-EC-003: Login dengan kredensial invalid')
    @allure.severity('normal')
    def test_login_invalid(self, driver):
        page = SauceDemoLoginPage(driver)
        page.login('invalid_user', 'wrongpassword')
        assert page.is_login_failed(), 'Login invalid harus gagal'

    @pytest.mark.parametrize('row', load_csv('saucedemo_login_data.csv'))
    def test_login_ddt(self, driver, row):
        page = SauceDemoLoginPage(driver)
        page.login(row['username'], row['password'])
        if row['expected'] == 'PASS':
            assert page.is_login_successful(), \
                f"[{row['description']}] Login seharusnya BERHASIL"
        else:
            assert page.is_login_failed(), \
                f"[{row['description']}] Login seharusnya GAGAL"