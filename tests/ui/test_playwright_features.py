
import pytest
from playwright.sync_api import expect


@pytest.mark.ui
def test_common_playwright_features(page):
    page.goto("/")

    expect(page).to_have_title("Swag Labs")
    expect(page.locator("body")).to_be_visible()
