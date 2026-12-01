import pytest

from framework.pages.login_page import LoginPage
from framework.pages.post_page import PostPage
from framework.pages.register_page import RegisterPage


def _login_as(driver, base_url, username, password="secret123"):
    RegisterPage(driver).open_page(base_url).register(username, password)
    login_page = LoginPage(driver)
    login_page.wait_for_url_contains("/auth/login")
    login_page.login(username, password)
    assert login_page.is_logged_in()


@pytest.mark.ui
@pytest.mark.smoke
def test_create_post_appears_on_feed(driver, base_url):
    _login_as(driver, base_url, "adil")

    post_page = PostPage(driver)
    post_page.create_post("Selenium POM Guide", "Automated UI test post content.")

    assert "Selenium POM Guide" in post_page.get_post_titles()
    assert "Automated UI test post content." in post_page.get_post_bodies()
    assert any("by adil" in meta for meta in post_page.get_post_authors())


@pytest.mark.ui
def test_update_post_reflects_changes_on_feed(driver, base_url):
    _login_as(driver, base_url, "adil")

    post_page = PostPage(driver)
    post_page.create_post("Draft Title", "Draft body")
    post_page.click_first_edit().update_post("Final Title", "Updated body content")

    titles = post_page.get_post_titles()
    assert "Final Title" in titles
    assert "Draft Title" not in titles
    assert "Updated body content" in post_page.get_post_bodies()


@pytest.mark.ui
def test_delete_post_accepts_confirmation_and_removes_entry(driver, base_url):
    _login_as(driver, base_url, "adil")

    post_page = PostPage(driver)
    post_page.create_post("Temporary Post", "Will be deleted")
    assert "Temporary Post" in post_page.get_post_titles()

    post_page.click_first_edit().delete_current_post()

    assert "Temporary Post" not in post_page.get_post_titles()


@pytest.mark.ui
def test_create_post_empty_title_stays_on_create_page(driver, base_url):
    _login_as(driver, base_url, "adil")

    post_page = PostPage(driver)
    post_page.click_new_post().enter_body("Body without title").click_save()

    assert "/create" in post_page.current_url


@pytest.mark.ui
def test_other_user_cannot_see_edit_link_for_authors_post(driver, base_url):
    _login_as(driver, base_url, "author_one")
    post_page = PostPage(driver)
    post_page.create_post("Author One Post", "Owned content")
    assert post_page.has_edit_links()
    LoginPage(driver).logout()
    _login_as(driver, base_url, "author_two")
    assert "Author One Post" in post_page.get_post_titles()
    assert not post_page.has_edit_links()
