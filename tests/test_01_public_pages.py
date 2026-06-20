import pytest

from pages.public_pages import HomePage, PublicPage, ResearchPage, PricingPage, AboutPage, PoseidonPage, LegalPage
from pages.superj_page import SuperJPage


@pytest.mark.smoke
@pytest.mark.public
@pytest.mark.parametrize("path, expected", [
    ("/", ["Hercules", "research"]),
    ("/research", ["Research", "Amul", "ICICI"]),
    ("/pricing", ["Pricing", "Free", "Starter"]),
    ("/about", ["About", "Hercules", "Trusted"]),
    ("/poseidon", ["Poseidon", "Hercules", "Super"]),
    ("/privacy", ["Privacy", "policy"]),
    ("/terms", ["Terms", "conditions"]),
])
def test_public_routes_load_without_error(page, path, expected):
    PublicPage(page).open_path(path).assert_loaded_public(expected).assert_no_horizontal_overflow()


@pytest.mark.smoke
@pytest.mark.superj
def test_superj_landing_loads(page):
    SuperJPage(page).open().assert_loaded().assert_no_horizontal_overflow()


@pytest.mark.regression
def test_home_refresh_back_forward(page):
    home = HomePage(page).open().assert_loaded()
    page.reload(wait_until="domcontentloaded")
    home.action_wait()
    home.assert_loaded()
    home.go_to_research()
    assert "/research" in page.url or page.get_by_text("Research").count() > 0
    home.go_back()
    home.assert_page_ok()
    home.go_forward()
    home.assert_page_ok()
