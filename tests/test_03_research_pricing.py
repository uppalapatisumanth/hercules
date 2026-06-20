import pytest

from pages.public_pages import ResearchPage, PricingPage


@pytest.mark.smoke
@pytest.mark.parametrize("brand", ["Amul", "ICICI", "SBI", "Greenply", "Kotak", "Imperial Blue"])
def test_research_case_studies_open_or_route_validates(page, brand):
    research = ResearchPage(page).open().assert_loaded()
    research.click_case_study(brand).assert_page_ok()


@pytest.mark.regression
def test_research_try_hercules_now(page):
    ResearchPage(page).open().assert_loaded().click_try_hercules_now().assert_page_ok()


@pytest.mark.smoke
def test_pricing_page_cards_and_upgrade_modal(page):
    pricing = PricingPage(page).open().assert_loaded()
    pricing.click_upgrade_starter().assert_page_ok()
    pricing.close_modal_if_open().assert_page_ok()


@pytest.mark.regression
def test_pricing_refresh_and_modal_close_safety(page):
    pricing = PricingPage(page).open().assert_loaded()
    page.reload(wait_until="domcontentloaded")
    pricing.action_wait()
    pricing.assert_loaded()
    pricing.close_modal_if_open().close_modal_if_open().assert_page_ok()
