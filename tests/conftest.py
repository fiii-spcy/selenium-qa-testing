# tests/conftest.py
import csv
import os

import pytest

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import WebDriver
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver_instance = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    yield driver_instance

    driver_instance.quit()


@pytest.fixture(scope="function")
def login_page(driver: WebDriver):
    from pages.login_page import LoginPage

    return LoginPage(driver)


@pytest.fixture(scope="function")
def dashboard_page(driver: WebDriver):
    from pages.dashboard_page import DashboardPage

    return DashboardPage(driver)


@pytest.fixture(scope="function")
def register_page(driver: WebDriver):
    from pages.register_page import RegisterPage

    return RegisterPage(driver)


def load_csv(filename):
    """Baca file CSV dari folder data dan kembalikan sebagai list of dict."""
    filepath = os.path.join("data", filename)

    with open(filepath, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return [row for row in reader]
    
@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    if os.getenv("CI"):
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")

    driver_instance = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    yield driver_instance

    driver_instance.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")

        if driver:
            os.makedirs("reports/screenshots", exist_ok=True)

            name = (
                item.nodeid
                .replace("/", "_")
                .replace("::", "_")
                .replace("[", "_")
                .replace("]", "_")
            )

            driver.save_screenshot(f"reports/screenshots/{name}.png")

            print(f"\nScreenshot disimpan: {name}.png")