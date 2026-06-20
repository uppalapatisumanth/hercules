import re
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

from utils.config import config


@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="function")
def browser_context(playwright_instance):
    launch_kwargs = {
        "headless": config.headless,
        "slow_mo": config.slow_mo_ms,
        "args": ["--start-maximized"],
    }
    if config.browser_channel:
        launch_kwargs["channel"] = config.browser_channel
    if config.executable_path:
        launch_kwargs["executable_path"] = config.executable_path

    browser = playwright_instance.chromium.launch(**launch_kwargs)
    context = browser.new_context(
        ignore_https_errors=True,
        viewport=None,
        no_viewport=True,
    )
    context.set_default_timeout(config.default_timeout_ms)
    context.set_default_navigation_timeout(config.default_timeout_ms)
    yield context
    context.close()
    browser.close()


@pytest.fixture(scope="function")
def page(browser_context, request):
    page = browser_context.new_page()
    yield page
    if getattr(request.node, "rep_call", None) and request.node.rep_call.failed:
        Path("screenshots").mkdir(exist_ok=True)
        safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", request.node.nodeid)
        page.screenshot(path=f"screenshots/{safe_name}.png", full_page=True)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


@pytest.fixture(scope="function")
def require_auth():
    if not config.run_auth_tests:
        pytest.skip("Set RUN_AUTH_TESTS=true in .env to run auth tests")
    if not config.test_email or not config.test_password:
        pytest.skip("TEST_EMAIL and TEST_PASSWORD are required")


@pytest.fixture(scope="function")
def require_recorded():
    if not config.run_recorded_flow:
        pytest.skip("Set RUN_RECORDED_FLOW=true in .env to replay the full recorder flow")
