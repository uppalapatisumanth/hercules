import time
from typing import Optional

from playwright.sync_api import Page, Locator, expect, TimeoutError as PlaywrightTimeoutError

from utils.config import config


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.action_wait_seconds = config.action_wait_seconds

    def action_wait(self):
        if self.action_wait_seconds > 0:
            time.sleep(self.action_wait_seconds)

    def goto(self, url: str):
        self.page.goto(url, wait_until="domcontentloaded")
        try:
            self.page.wait_for_load_state("networkidle", timeout=10000)
        except PlaywrightTimeoutError:
            # Many modern apps keep analytics/websocket requests open.
            pass
        self.action_wait()
        return self

    def wait_body(self):
        expect(self.page.locator("body")).to_be_visible(timeout=config.default_timeout_ms)
        return self

    def assert_page_ok(self):
        self.wait_body()
        body_text = self.page.locator("body").inner_text(timeout=10000).lower()
        hard_error_markers = ["application error", "server error", "internal server error"]
        assert not any(marker in body_text for marker in hard_error_markers), f"Error marker visible on {self.page.url}"
        return self

    def assert_contains_any(self, texts: list[str]):
        self.wait_body()
        body_text = self.page.locator("body").inner_text(timeout=10000).lower()
        assert any(text.lower() in body_text for text in texts), f"Expected any of {texts} on {self.page.url}"
        return self

    def visible(self, locator: Locator, timeout: int = 2000) -> bool:
        try:
            return locator.first.is_visible(timeout=timeout)
        except Exception:
            return False

    def count(self, locator: Locator) -> int:
        try:
            return locator.count()
        except Exception:
            return 0

    def click(self, locator: Locator, timeout: Optional[int] = None):
        loc = locator.first
        loc.wait_for(state="visible", timeout=timeout or config.default_timeout_ms)
        loc.click(timeout=timeout or config.default_timeout_ms)
        self.action_wait()
        return self

    def force_click(self, locator: Locator, timeout: Optional[int] = None):
        loc = locator.first
        loc.wait_for(state="attached", timeout=timeout or config.default_timeout_ms)
        loc.click(timeout=timeout or config.default_timeout_ms, force=True)
        self.action_wait()
        return self

    def js_click(self, locator: Locator):
        loc = locator.first
        loc.wait_for(state="attached", timeout=config.default_timeout_ms)
        loc.evaluate("el => el.click()")
        self.action_wait()
        return self

    def safe_click(self, locator: Locator):
        last_error = None
        for method in (self.click, self.force_click, self.js_click):
            try:
                return method(locator)
            except Exception as exc:
                last_error = exc
        raise last_error

    def click_if_visible(self, locator: Locator) -> bool:
        if self.count(locator) == 0:
            return False
        try:
            self.safe_click(locator)
            return True
        except Exception:
            return False

    def fill(self, locator: Locator, value: str):
        loc = locator.first
        loc.wait_for(state="visible", timeout=config.default_timeout_ms)
        loc.fill(value)
        self.action_wait()
        return self

    def press(self, locator: Locator, key: str):
        loc = locator.first
        loc.wait_for(state="visible", timeout=config.default_timeout_ms)
        loc.press(key)
        self.action_wait()
        return self

    def check(self, locator: Locator):
        loc = locator.first
        loc.wait_for(state="attached", timeout=config.default_timeout_ms)
        loc.check(force=True)
        self.action_wait()
        return self

    def hover(self, locator: Locator):
        loc = locator.first
        loc.wait_for(state="visible", timeout=config.default_timeout_ms)
        loc.hover()
        self.action_wait()
        return self

    def scroll_to(self, locator: Locator):
        loc = locator.first
        loc.scroll_into_view_if_needed(timeout=config.default_timeout_ms)
        self.action_wait()
        return self

    def scroll_bottom(self):
        self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        self.action_wait()
        return self

    def go_back(self):
        self.page.go_back(wait_until="domcontentloaded")
        self.action_wait()
        return self

    def go_forward(self):
        self.page.go_forward(wait_until="domcontentloaded")
        self.action_wait()
        return self

    def role(self, role: str, name: Optional[str] = None, exact: bool = False) -> Locator:
        if name is None:
            return self.page.get_by_role(role)
        return self.page.get_by_role(role, name=name, exact=exact)

    def text(self, value: str, exact: bool = False) -> Locator:
        return self.page.get_by_text(value, exact=exact)

    def link(self, name: str, exact: bool = False) -> Locator:
        return self.role("link", name=name, exact=exact)

    def button(self, name: str, exact: bool = False) -> Locator:
        return self.role("button", name=name, exact=exact)

    def textbox(self, name: str) -> Locator:
        return self.role("textbox", name=name)

    def click_text_or_role(self, label: str):
        candidates = [
            self.page.get_by_role("link", name=label),
            self.page.get_by_role("button", name=label),
            self.page.get_by_text(label, exact=True),
            self.page.get_by_text(label),
        ]
        for loc in candidates:
            if self.click_if_visible(loc):
                return self
        raise AssertionError(f"Could not click label: {label}")

    def assert_no_horizontal_overflow(self):
        overflow = self.page.evaluate("document.documentElement.scrollWidth > document.documentElement.clientWidth + 2")
        assert overflow is False, f"Page has horizontal overflow: {self.page.url}"
        return self

    def expect_popup_from_click(self, locator: Locator):
        with self.page.expect_popup() as popup_info:
            self.safe_click(locator)
        popup = popup_info.value
        popup.wait_for_load_state("domcontentloaded")
        self.action_wait()
        return popup

    def maybe_open_route(self, href_or_url: str):
        if href_or_url.startswith("http"):
            self.goto(href_or_url)
        else:
            self.goto(config.base_url + href_or_url)
        return self
