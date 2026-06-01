# tests/test_login_ddt.py
import pytest

from pages.login_page import LoginPage
from tests.conftest import load_csv


class TestLoginDDT:
    @pytest.mark.parametrize("row", load_csv("login_data.csv"))
    def test_login_from_csv(self, driver, row):
        page = LoginPage(driver)

        username = row["username"]
        password = row["password"]
        expected = row["expected"]
        description = row["description"]

        page.login(username, password)

        if expected == "PASS":
            assert page.is_login_successful(), f"{description} seharusnya berhasil"
        else:
            assert page.is_login_failed(), f"{description} seharusnya gagal"