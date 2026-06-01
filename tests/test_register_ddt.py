# tests/test_register_ddt.py
import pytest

from tests.conftest import load_csv


class TestRegisterDDT:
    @pytest.mark.parametrize("row", load_csv("register_data.csv"))
    def test_register_from_csv(self, register_page, row):
        first_name = row["first_name"].strip()
        last_name = row["last_name"].strip()
        username = row["username"].strip()
        password = row["password"].strip()
        expected = row["expected"]
        description = row["description"]

        register_page.navigate()

        if first_name:
            register_page.enter_first_name(first_name)

        if last_name:
            register_page.enter_last_name(last_name)

        if username:
            register_page.enter_username(username)

        if password:
            register_page.enter_password(password)

        register_page.click_register()

        if expected == "ALL_EMPTY":
            assert register_page.is_first_name_invalid(), f"{description}: First Name harus invalid"
            assert register_page.is_last_name_invalid(), f"{description}: Last Name harus invalid"
            assert register_page.is_username_invalid(), f"{description}: UserName harus invalid"
            assert register_page.is_password_invalid(), f"{description}: Password harus invalid"

        elif expected == "FIRST_NAME_EMPTY":
            assert register_page.is_first_name_invalid(), f"{description}: First Name harus invalid"

        elif expected == "LAST_NAME_EMPTY":
            assert register_page.is_last_name_invalid(), f"{description}: Last Name harus invalid"

        elif expected == "USERNAME_EMPTY":
            assert register_page.is_username_invalid(), f"{description}: UserName harus invalid"

        elif expected == "PASSWORD_EMPTY":
            assert register_page.is_password_invalid(), f"{description}: Password harus invalid"

        elif expected == "PASSWORD_INVALID":
            message = register_page.get_password_error_message()
            assert (
        "Password" in message or "reCaptcha" in message
    ), f"{description}: Sistem harus menolak registrasi karena password tidak valid atau reCAPTCHA belum diverifikasi"

        elif expected == "VALID_DATA":
            assert not register_page.is_first_name_invalid(), f"{description}: First Name harus valid"
            assert not register_page.is_last_name_invalid(), f"{description}: Last Name harus valid"
            assert not register_page.is_username_invalid(), f"{description}: UserName harus valid"
            assert not register_page.is_password_invalid(), f"{description}: Password harus valid"