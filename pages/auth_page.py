from playwright.sync_api import expect

from pages.base_page import BasePage
from utils.config import config


class AuthPage(BasePage):
    def open_login(self):
        return self.goto(config.base_url + "/login")

    def open_signup(self):
        return self.goto(config.base_url + "/signup")

    def assert_login_loaded(self):
        self.assert_page_ok().assert_contains_any(["Log in", "Login", "email", "password"])
        return self

    def assert_signup_loaded(self):
        self.assert_page_ok().assert_contains_any(["Sign Up", "Create", "email", "password"])
        return self

    def login(self, email: str, password: str):
        self.open_login().assert_login_loaded()
        self.fill(self.page.get_by_role("textbox", name="Enter your email"), email)
        self.fill(self.page.get_by_role("textbox", name="Enter your password"), password)
        # In recorder one blank icon button is clicked before Log In.
        self.click_if_visible(self.page.get_by_role("button").filter(has_text=""))
        self.click_if_visible(self.page.get_by_role("button", name="Log In"))
        self.action_wait()
        return self

    def invalid_login(self, email: str, password: str):
        self.login(email, password)
        self.assert_contains_any(["Invalid email or password", "invalid", "wrong", "incorrect", "password"])
        return self

    def signup_until_otp(self, email: str, password: str):
        self.open_signup().assert_signup_loaded()
        self.fill(self.page.get_by_role("textbox", name="Enter your email"), email)
        self.fill(self.page.get_by_role("textbox", name="Enter your password"), password)
        self.fill(self.page.get_by_role("textbox", name="Confirm password"), password)
        self.check(self.page.get_by_label("", exact=True))
        self.safe_click(self.page.get_by_role("button", name="Sign Up"))
        self.action_wait()
        return self

    def verify_otp_and_onboard(self, otp: str, full_name: str):
        self.fill(self.page.get_by_role("textbox", name="Enter 6-digit OTP"), otp)
        self.safe_click(self.page.get_by_role("button", name="Verify OTP"))
        self.fill(self.page.get_by_role("textbox", name="Full name"), full_name)
        self.safe_click(self.page.get_by_role("button", name="Next right arrow"))
        self.click_if_visible(self.page.get_by_role("button", name="Others Others"))
        self.click_if_visible(self.page.get_by_role("button", name="Product Development Product"))
        return self
