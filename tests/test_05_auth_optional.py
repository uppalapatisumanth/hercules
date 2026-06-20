import pytest

from pages.auth_page import AuthPage
from utils.config import config


@pytest.mark.auth
def test_login_page_loads(page):
    AuthPage(page).open_login().assert_login_loaded()


@pytest.mark.auth
def test_signup_page_loads(page):
    AuthPage(page).open_signup().assert_signup_loaded()


@pytest.mark.auth
def test_invalid_login_shows_error(page):
    AuthPage(page).invalid_login("invalid_user@example.com", "WrongPassword123")


@pytest.mark.auth
def test_valid_login_optional(page, require_auth):
    AuthPage(page).login(config.test_email, config.test_password).assert_page_ok()


@pytest.mark.auth
def test_signup_until_otp_optional(page, require_auth):
    if not config.test_signup_email:
        pytest.skip("TEST_SIGNUP_EMAIL is required")
    AuthPage(page).signup_until_otp(config.test_signup_email, config.test_signup_password).assert_page_ok()
