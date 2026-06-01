# tests/test_login.py
class TestLogin:
    def test_login_valid(self, login_page):
        login_page.login("tomsmith", "SuperSecretPassword!")

        assert login_page.is_login_successful(), "Login valid harus berhasil"

    def test_login_invalid_password(self, login_page):
        login_page.login("tomsmith", "wrongpassword")

        assert login_page.is_login_failed(), "Login dengan password salah harus gagal"

    def test_login_empty_username(self, login_page):
        login_page.login("", "SuperSecretPassword!")

        assert login_page.is_login_failed(), "Login tanpa username harus gagal"

    def test_flash_message_content(self, login_page):
        login_page.login("wronguser", "wrongpass")

        message = login_page.get_flash_message()

        assert "invalid" in message.lower(), f"Pesan error tidak sesuai: {message}"

    def test_logout_after_success_login(self, login_page, dashboard_page):
        login_page.login("tomsmith", "SuperSecretPassword!")

        assert dashboard_page.is_on_dashboard(), "User harus berada di halaman dashboard"

        dashboard_page.logout()

        assert login_page.is_login_failed() or "login" in login_page.get_current_url()