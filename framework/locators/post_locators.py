from selenium.webdriver.common.by import By


class PostLocators:
    NEW_POST_LINK = (By.CSS_SELECTOR, "section.content header a.action")
    TITLE_INPUT = (By.ID, "title")
    BODY_INPUT = (By.ID, "body")
    SAVE_BUTTON = (By.CSS_SELECTOR, "input[type='submit'][value='Save']")
    DELETE_BUTTON = (By.CSS_SELECTOR, "input.danger[type='submit'][value='Delete']")
    POST_ARTICLES = (By.CSS_SELECTOR, "article.post")
    POST_TITLES = (By.CSS_SELECTOR, "article.post header h1")
    POST_BODIES = (By.CSS_SELECTOR, "article.post p.body")
    POST_META = (By.CSS_SELECTOR, "article.post .about")
    EDIT_LINKS = (By.LINK_TEXT, "Edit")
