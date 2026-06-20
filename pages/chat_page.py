from pages.base_page import BasePage
from utils.config import config


class ChatPage(BasePage):
    def open_chat(self, chat_id: str):
        return self.goto(f"{config.base_url}/ai/chat/{chat_id}")

    def answer_question(self, answer: str):
        self.fill(self.page.get_by_role("textbox", name="Type your answer"), answer)
        for locator in [
            self.page.locator(".-rotate-90"),
            self.page.locator(".-rotate-90 > path"),
            self.page.locator(r".w-\\[24px\\]"),
        ]:
            if self.click_if_visible(locator):
                return self
        return self

    def select_option(self, name: str):
        self.click_if_visible(self.page.get_by_role("button", name=name))
        return self

    def share_brief_actions(self):
        for label in ["Share brief", "Copy link", "Copy brief"]:
            self.click_if_visible(self.page.get_by_role("button", name=label))
        return self
