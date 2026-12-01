from selenium.webdriver.common.by import By


class NavLocators:
    REGISTER_LINK = (By.LINK_TEXT, "Register")
    LOGIN_LINK = (By.LINK_TEXT, "Log In")
    LOGOUT_LINK = (By.LINK_TEXT, "Log Out")
    LOGGED_IN_USER = (By.CSS_SELECTOR, "nav ul li span")
    FLASH_MESSAGE = (By.CLASS_NAME, "flash")
    PAGE_HEADING = (By.CSS_SELECTOR, "section.content header h1")


class LoginLocators:
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "input[type='submit'][value='Log In']")


class RegisterLocators:
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "input[type='submit'][value='Register']")
