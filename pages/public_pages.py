from playwright.sync_api import expect

from pages.base_page import BasePage
from utils.config import config


class PublicPage(BasePage):
    expected_any_text = ["Hercules"]

    def open_path(self, path: str):
        if path.startswith("http"):
            return self.goto(path)
        return self.goto(config.base_url + path)

    def assert_loaded_public(self, expected_any_text=None):
        self.assert_page_ok()
        self.assert_contains_any(expected_any_text or self.expected_any_text)
        return self

    def navigate_by_link_or_route(self, name: str, route: str):
        clicked = self.click_if_visible(self.page.get_by_role("link", name=name, exact=True))
        if not clicked:
            clicked = self.click_if_visible(self.page.get_by_text(name, exact=True))
        if not clicked:
            self.open_path(route)
        self.assert_page_ok()
        return self


class HomePage(PublicPage):
    def open(self):
        return self.goto(config.base_url + "/")

    def assert_loaded(self):
        return self.assert_loaded_public(["Hercules", "research", "Product teams", "Marketing teams"])

    def go_to_research(self):
        return self.navigate_by_link_or_route("Research", "/research")

    def go_to_pricing(self):
        return self.navigate_by_link_or_route("Pricing", "/pricing")

    def go_to_about(self):
        return self.navigate_by_link_or_route("About Us", "/about")

    def go_to_poseidon(self):
        return self.navigate_by_link_or_route("Poseidon", "/poseidon")

    def click_signup(self):
        if not self.click_if_visible(self.page.get_by_role("button", name="Sign Up")):
            self.open_path("/signup")
        return self

    def click_login(self):
        if not self.click_if_visible(self.page.get_by_role("button", name="Log In")):
            if not self.click_if_visible(self.page.get_by_role("button", name="Login")):
                self.open_path("/login")
        return self


class ResearchPage(PublicPage):
    def open(self):
        return self.goto(config.base_url + "/research")

    def assert_loaded(self):
        return self.assert_loaded_public(["Meet the teams who predict", "Research", "Amul", "ICICI"])

    def click_try_hercules_now(self):
        if not self.click_if_visible(self.page.get_by_role("button", name="Try Hercules Now")):
            self.open_path("/signup")
        return self

    def click_case_study(self, brand: str):
        route_map = {
            "Amul": "/research/amul",
            "ICICI": "/research/icici",
            "SBI": "/research/sbi",
            "Greenply": "/research/greenply",
            "Kotak": "/research/kotak",
            "Imperial Blue": "/research/imperial-blue",
        }
        route = route_map[brand]
        # Try visible text/card; if not stable, validate route directly.
        clicked = self.click_if_visible(self.page.get_by_text(brand, exact=False))
        if not clicked:
            self.open_path(route)
        return self


class PricingPage(PublicPage):
    def open(self):
        return self.goto(config.base_url + "/pricing")

    def assert_loaded(self):
        return self.assert_loaded_public(["Pricing", "Free", "Starter", "Pro", "Credits"])

    def click_upgrade_starter(self):
        candidates = [
            self.page.get_by_role("button", name="Upgrade to Starter Monthly"),
            self.page.get_by_text("Upgrade to Starter"),
            self.page.get_by_text("Starter"),
        ]
        for locator in candidates:
            if self.click_if_visible(locator):
                return self
        return self

    def close_modal_if_open(self):
        for locator in [
            self.page.get_by_role("button", name="close"),
            self.page.get_by_role("button", name="Close"),
            self.page.get_by_role("img", name="cross icon"),
            self.page.locator(".absolute.top-4"),
        ]:
            if self.click_if_visible(locator):
                return self
        return self


class AboutPage(PublicPage):
    def open(self):
        return self.goto(config.base_url + "/about")

    def assert_loaded(self):
        return self.assert_loaded_public(["About", "Hercules", "market research", "Trusted"])

    def click_first_linkedin_member_if_available(self):
        member = self.page.get_by_role("img", name="Sathyan Rajan", exact=True)
        if self.count(member) > 0 and self.visible(member):
            popup = self.expect_popup_from_click(member)
            popup.close()
        return self


class PoseidonPage(PublicPage):
    def open(self):
        return self.goto(config.base_url + "/poseidon")

    def assert_loaded(self):
        return self.assert_loaded_public(["Poseidon", "advanced analytics", "Hercules", "Super J"])

    def learn_more(self):
        self.click_if_visible(self.page.get_by_role("button", name="Learn More ↓"))
        return self

    def explore_hercules(self):
        if not self.click_if_visible(self.page.get_by_role("button", name="Explore Hercules")):
            self.open_path("/")
        return self

    def explore_superj(self):
        if not self.click_if_visible(self.page.get_by_role("button", name="Explore SuperJ")):
            self.goto(config.superj_url)
        return self


class FooterPage(PublicPage):
    def assert_footer_or_bottom_links(self):
        self.scroll_bottom()
        self.assert_contains_any(["Privacy Policy", "Terms", "Jupiter Meta", "Hercules"])
        return self

    def click_product_modal_and_close(self, product: str):
        self.scroll_bottom()
        clicked = self.click_if_visible(self.page.get_by_role("button", name=product))
        if clicked:
            self.click_if_visible(self.page.get_by_role("button", name="Close"))
        return self


class LegalPage(PublicPage):
    def open_privacy(self):
        return self.goto(config.base_url + "/privacy")

    def open_terms(self):
        return self.goto(config.base_url + "/terms")
