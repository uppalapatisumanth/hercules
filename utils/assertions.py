from playwright.sync_api import Page, expect


def assert_url_contains(page: Page, fragment: str):
    assert fragment in page.url, f"Expected URL to contain {fragment!r}, actual URL: {page.url}"


def assert_not_error_page(page: Page):
    body = page.locator("body")
    expect(body).to_be_visible()
    text = body.inner_text(timeout=5000).lower()
    error_markers = ["404", "500", "application error", "server error", "not found"]
    assert not any(marker in text for marker in error_markers), f"Error marker found in page body: {page.url}"


def assert_body_has_any_text(page: Page, expected_texts: list[str]):
    body_text = page.locator("body").inner_text(timeout=10000).lower()
    missing_all = [text for text in expected_texts if text.lower() in body_text]
    assert missing_all, f"None of the expected texts were found: {expected_texts}. URL: {page.url}"
