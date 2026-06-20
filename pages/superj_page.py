from pages.base_page import BasePage
from utils.config import config


class SuperJPage(BasePage):
    def open(self):
        return self.goto(config.superj_url)

    def assert_loaded(self):
        self.assert_page_ok().assert_contains_any(["SuperJ", "SUPER J", "surveys", "rewards"])
        return self

    def open_login_popup(self):
        if not self.click_if_visible(self.page.get_by_role("button", name="Log in")):
            self.click_if_visible(self.page.get_by_role("button", name="Login"))
        self.assert_contains_any(["Enter your phone number", "phone number", "Welcome"])
        return self

    def close_login_popup(self):
        self.click_if_visible(self.page.get_by_role("button", name="close login superj"))
        return self

    def open_download_popup(self):
        self.click_if_visible(self.page.get_by_role("button", name="Download the App arrow icon"))
        self.assert_contains_any(["Download", "QR", "SuperJ", "App"])
        return self

    def close_download_popup(self):
        self.click_if_visible(self.page.get_by_role("button", name="scanner close"))
        return self

    def open_info_popup(self):
        # The clickable word may be "SuperJ" / "Super J" depending on current DOM.
        if not self.click_if_visible(self.page.get_by_text("SuperJ", exact=True)):
            self.click_if_visible(self.page.get_by_text("Super J", exact=True))
        self.assert_contains_any(["Answer Surveys Earn Rewards", "Earn Rewards", "anonymous"])
        return self

    def close_info_popup(self):
        self.click_if_visible(self.page.get_by_role("button", name="close login superj"))
        return self
