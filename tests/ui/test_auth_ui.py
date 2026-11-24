import pytest

from framework.locators.auth_locators import NavLocators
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


@pytest.mark.ui
def test_register_duplicate_username_displays_flash_error(driver, base_url):
    register_page = RegisterPage(driver).open_page(base_url)
    register_page.register("alice", "pw1")
    register_page.wait_for_url_contains("/auth/login")

    register_page.open_page(base_url).register("alice", "pw2")

    assert register_page.get_flash_message() == "User alice is already registered."


@pytest.mark.ui
@pytest.mark.parametrize(
    ("username", "password", "expected_error"),
    [
        ("unknown_user", "secret123", "Incorrect username."),
        ("ibadat", "wrong_pass", "Incorrect password."),
    ],
)
def test_login_invalid_credentials_displays_flash_error(
    driver, base_url, username, password, expected_error
):
    RegisterPage(driver).open_page(base_url).register("ibadat", "secret123")

    login_page = LoginPage(driver)
    login_page.wait_for_url_contains("/auth/login")
    login_page.login(username, password)

    assert login_page.get_flash_message() == expected_error
    assert not login_page.is_logged_in()


@pytest.mark.ui
def test_logout_ends_session_and_shows_login_link(driver, base_url):
    RegisterPage(driver).open_page(base_url).register("ibadat", "secret123")

    login_page = LoginPage(driver)
    login_page.wait_for_url_contains("/auth/login")
    login_page.login("ibadat", "secret123")
    assert login_page.is_logged_in()

    login_page.logout()

    assert not login_page.is_logged_in()
    assert login_page.is_visible(NavLocators.LOGIN_LINK)


@pytest.mark.ui
def test_unauthenticated_create_redirects_to_login(driver, base_url):
    login_page = LoginPage(driver)
    login_page.open(f"{base_url}/create")
    login_page.wait_for_url_contains("/auth/login")

    assert "/auth/login" in login_page.current_url
    assert login_page.get_heading() == "Log In"
