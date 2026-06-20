import json
from pathlib import Path

import pytest

from pages.public_pages import PublicPage
from utils.config import config


ROOT = Path(__file__).resolve().parents[1]
TEST_CASES = json.loads((ROOT / "data" / "test_cases.json").read_text(encoding="utf-8"))
MODULE_ROUTES = json.loads((ROOT / "data" / "module_route_map.json").read_text(encoding="utf-8"))


def representative_cases():
    selected = []
    seen = set()
    priority_order = {"High": 0, "Medium": 1, "Low": 2}
    sorted_cases = sorted(
        TEST_CASES,
        key=lambda c: (c.get("Screen / Module", ""), priority_order.get(str(c.get("Priority")), 9), c.get("STEP", 9999)),
    )
    for case in sorted_cases:
        module = case.get("Screen / Module")
        if module not in seen and module in MODULE_ROUTES:
            selected.append(case)
            seen.add(module)
    return selected


@pytest.mark.generated
@pytest.mark.smoke
@pytest.mark.parametrize("case", representative_cases(), ids=lambda c: c["Test Case ID"])
def test_representative_spreadsheet_modules_load(page, case):
    module = case["Screen / Module"]
    route = MODULE_ROUTES[module]
    target = route if route.startswith("http") else config.base_url + route
    PublicPage(page).goto(target).assert_page_ok().assert_no_horizontal_overflow()


@pytest.mark.generated
def test_spreadsheet_has_expected_volume_and_modules():
    assert len(TEST_CASES) >= 1500
    modules = {case["Screen / Module"] for case in TEST_CASES}
    expected = {
        "Global Header & Navigation",
        "Home Page - Hero",
        "Research Page",
        "Pricing Page",
        "About Us Page",
        "Poseidon Page",
        "Super J Landing Page",
    }
    assert expected.issubset(modules)
