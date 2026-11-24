import pytest

from framework.pages.login_page import LoginPage
from framework.pages.register_page import RegisterPage


@pytest.mark.ui
@pytest.mark.smoke
def test_register_new_user_redirects_to_login(driver, base_url):
    register_page = RegisterPage(driver).open_page(base_url)
    register_page.register("ibadat", "secret123")
    register_page.wait_for_url_contains("/auth/login")

    login_page = LoginPage(driver)
    assert "/auth/login" in login_page.current_url
    assert login_page.get_heading() == "Log In"


@pytest.mark.ui
@pytest.mark.smoke
def test_login_valid_user_shows_username_in_nav(driver, base_url):
    RegisterPage(driver).open_page(base_url).register("ibadat", "secret123")

    login_page = LoginPage(driver)
    login_page.wait_for_url_contains("/auth/login")
    login_page.login("ibadat", "secret123")

    assert login_page.is_logged_in()
    assert login_page.get_logged_in_username() == "ibadat"
    assert login_page.current_url.rstrip("/") == base_url
