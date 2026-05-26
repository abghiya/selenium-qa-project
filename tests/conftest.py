# tests/conftest.py 
import pytest 
import os
from selenium import webdriver 
from selenium.webdriver.chrome.service import Service 
from webdriver_manager.chrome import ChromeDriverManager 
  
@pytest.fixture(scope='function') 
def driver(): 
    """Fixture: buat driver baru setiap test, tutup setelah selesai""" 
    options = webdriver.ChromeOptions() 
    options.add_argument('--start-maximized') 
    # options.add_argument('--headless')  # aktifkan di CI/CD 
    d = webdriver.Chrome( 
        service=Service(ChromeDriverManager().install()), 
        options=options 
    ) 
    yield d  # <-- test berjalan di sini 
    d.quit() # <-- teardown otomatis setelah test 
  
@pytest.fixture(scope='function') 
def login_page(driver): 
    from pages.login_page import LoginPage 
    return LoginPage(driver)
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == 'call' and report.failed:
        driver = item.funcargs.get('driver')
        if driver:
            os.makedirs('reports/screenshots', exist_ok=True)
            # Nama file dari nama test, karakter khusus diganti _
            name = item.nodeid.replace('/', '_').replace('::', '_').replace('[', '_').replace(']', '_')
            screenshot_path = f'reports/screenshots/{name}.png'
            driver.save_screenshot(screenshot_path)
            print(f'\n📸 Screenshot disimpan: {screenshot_path}')