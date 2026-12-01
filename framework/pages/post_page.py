from framework.locators.post_locators import PostLocators
from framework.pages.base_page import BasePage


class PostPage(BasePage):
    """Page object for viewing, creating, editing, and deleting blog posts."""

    def open_index(self, base_url):
        self.open(f"{base_url}/")
        return self

    def click_new_post(self):
        self.click(PostLocators.NEW_POST_LINK)
        return self

    def enter_title(self, title):
        self.type_text(PostLocators.TITLE_INPUT, title)
        return self

    def enter_body(self, body):
        self.type_text(PostLocators.BODY_INPUT, body)
        return self

    def click_save(self):
        self.click(PostLocators.SAVE_BUTTON)

    def create_post(self, title, body):
        self.click_new_post()
        self.enter_title(title)
        self.enter_body(body)
        self.click_save()
        self.find(PostLocators.NEW_POST_LINK)

    def click_first_edit(self):
        self.click(PostLocators.EDIT_LINKS)
        return self

    def update_post(self, title, body):
        self.enter_title(title)
        self.enter_body(body)
        self.click_save()
        self.find(PostLocators.NEW_POST_LINK)

    def delete_current_post(self):
        self.click(PostLocators.DELETE_BUTTON)
        self.accept_alert()
        self.find(PostLocators.NEW_POST_LINK)

    def get_post_titles(self):
        return [el.text for el in self.find_all(PostLocators.POST_TITLES)]

    def get_post_bodies(self):
        return [el.text for el in self.find_all(PostLocators.POST_BODIES)]

    def get_post_authors(self):
        return [el.text for el in self.find_all(PostLocators.POST_META)]

    def has_edit_links(self):
        return self.is_visible(PostLocators.EDIT_LINKS, timeout=2)
