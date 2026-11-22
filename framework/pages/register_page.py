from framework.locators.auth_locators import NavLocators, RegisterLocators
from framework.pages.base_page import BasePage


class RegisterPage(BasePage):
    """Page object for the Flaskr user registration screen."""

    def open_page(self, base_url):
        self.open(f"{base_url}/auth/register")
        return self

    def enter_username(self, username):
        self.type_text(RegisterLocators.USERNAME_INPUT, username)
        return self

    def enter_password(self, password):
        self.type_text(RegisterLocators.PASSWORD_INPUT, password)
        return self

    def click_submit(self):
        self.click(RegisterLocators.SUBMIT_BUTTON)

    def register(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_submit()

    def get_flash_message(self):
        return self.get_text(NavLocators.FLASH_MESSAGE)

    def get_heading(self):
        return self.get_text(NavLocators.PAGE_HEADING)
