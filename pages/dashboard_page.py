from pages.base_page import BasePage


class DashboardPage(BasePage):
    def open_settings(self):
        self.click_if_visible(self.page.get_by_text("Ssumanth"))
        self.click_if_visible(self.page.get_by_text("Settings", exact=True))
        return self

    def open_account_general(self):
        self.click_if_visible(self.page.get_by_role("button", name="Account"))
        self.click_if_visible(self.page.get_by_role("button", name="General"))
        return self

    def logout(self):
        self.click_if_visible(self.page.get_by_role("button", name="Logout"))
        self.click_if_visible(self.page.get_by_role("dialog").get_by_role("button", name="Logout"))
        return self

    def open_upgrade_and_close(self):
        self.click_if_visible(self.page.get_by_text("Upgrade plan"))
        self.click_if_visible(self.page.get_by_role("img", name="cross icon"))
        return self
