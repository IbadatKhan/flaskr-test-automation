from framework.locators.auth_locators import LoginLocators, NavLocators
from framework.pages.base_page import BasePage


class LoginPage(BasePage):
    """Page object for the Flaskr login screen and session navigation."""

    def open_page(self, base_url):
        self.open(f"{base_url}/auth/login")
        return self

    def enter_username(self, username):
        self.type_text(LoginLocators.USERNAME_INPUT, username)
        return self

    def enter_password(self, password):
        self.type_text(LoginLocators.PASSWORD_INPUT, password)
        return self

    def click_submit(self):
        self.click(LoginLocators.SUBMIT_BUTTON)

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_submit()

    def get_flash_message(self):
        return self.get_text(NavLocators.FLASH_MESSAGE)

    def get_heading(self):
        return self.get_text(NavLocators.PAGE_HEADING)

    def get_logged_in_username(self):
        return self.get_text(NavLocators.LOGGED_IN_USER)

    def is_logged_in(self):
        return self.is_visible(NavLocators.LOGOUT_LINK)

    def logout(self):
        self.click(NavLocators.LOGOUT_LINK)
