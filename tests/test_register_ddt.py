# tests/test_register_ddt.py
import pytest
import csv
import os
from pages.register_page import RegisterPage

def load_csv(filename):
    # Pakai path absolut relatif dari lokasi file ini
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    filepath = os.path.join(base_dir, 'data', filename)
    with open(filepath, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return [row for row in reader]

class TestRegisterDDT:
    @pytest.mark.parametrize('row', load_csv('register_data.csv'))
    def test_register(self, driver, row):
        page = RegisterPage(driver)
        page.navigate()
        page.fill_form(
            username=row['username'],
            email=row['email'],
            password=row['password'],
            confirm_password=row['confirm_password']
        )
        page.submit()

        if row['expected'] == 'PASS':
            assert page.is_register_successful(), \
                f"[{row['description']}] Registrasi seharusnya BERHASIL"
        else:
            assert page.is_register_failed(), \
                f"[{row['description']}] Registrasi seharusnya GAGAL"