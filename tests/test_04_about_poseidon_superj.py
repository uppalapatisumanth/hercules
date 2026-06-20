import pytest

from pages.public_pages import AboutPage, PoseidonPage, PublicPage
from pages.superj_page import SuperJPage
from utils.config import config


@pytest.mark.smoke
def test_about_page_and_linkedin_popup_if_available(page):
    AboutPage(page).open().assert_loaded().click_first_linkedin_member_if_available().assert_page_ok()


@pytest.mark.smoke
def test_poseidon_core_actions(page):
    poseidon = PoseidonPage(page).open().assert_loaded()
    poseidon.learn_more().assert_page_ok()
    poseidon.open()
    poseidon.explore_hercules().assert_page_ok()
    poseidon.open()
    poseidon.explore_superj().assert_page_ok()


@pytest.mark.smoke
@pytest.mark.superj
def test_superj_login_popup_open_close(page):
    SuperJPage(page).open().assert_loaded().open_login_popup().close_login_popup().assert_loaded()


@pytest.mark.regression
@pytest.mark.superj
def test_superj_download_popup_open_close(page):
    SuperJPage(page).open().assert_loaded().open_download_popup().close_download_popup().assert_loaded()


@pytest.mark.regression
@pytest.mark.superj
def test_superj_learn_more_info_popup_open_close(page):
    SuperJPage(page).open().assert_loaded().open_info_popup().close_info_popup().assert_page_ok()


@pytest.mark.regression
def test_superj_return_to_hercules_using_browser_back(page):
    p = PublicPage(page)
    p.goto(config.base_url + "/about").assert_page_ok()
    p.goto(config.superj_url).assert_page_ok()
    p.go_back().assert_page_ok()
