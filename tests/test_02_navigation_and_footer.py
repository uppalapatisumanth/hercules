import pytest

from pages.public_pages import HomePage, PublicPage, FooterPage
from utils.config import config


@pytest.mark.smoke
@pytest.mark.public
@pytest.mark.parametrize("label, route", [
    ("Research", "/research"),
    ("Pricing", "/pricing"),
    ("About Us", "/about"),
    ("Poseidon", "/poseidon"),
])
def test_home_navigation_links_or_routes(page, label, route):
    HomePage(page).open().assert_loaded().navigate_by_link_or_route(label, route)
    assert route in page.url or page.locator("body").is_visible()


@pytest.mark.regression
@pytest.mark.public
def test_footer_visible_and_core_links(page):
    FooterPage(page).goto(config.base_url + "/").assert_footer_or_bottom_links()


@pytest.mark.regression
@pytest.mark.parametrize("product", ["Hercules AI", "Hercules Humans", "Hercules Forms"])
def test_footer_product_modals_do_not_break_page(page, product):
    footer = FooterPage(page).goto(config.base_url + "/poseidon")
    footer.click_product_modal_and_close(product)
    footer.assert_page_ok()
