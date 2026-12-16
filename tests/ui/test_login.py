
import pytest
from playwright.sync_api import Page, expect

from config import settings


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1920, "height": 1080},
    }


@pytest.mark.ui
@pytest.mark.smoke
@pytest.mark.regression
def test_saucedemo_login_success(page: Page) -> None:

    # This sample test targets the demo application configured in .env.
    assert settings.TEST_USERNAME, "Set TEST_USERNAME in .env before running this test."
    assert settings.TEST_PASSWORD, "Set TEST_PASSWORD in .env before running this test."
    page.goto("/")

    # Verify login page
    expect(page.locator("[data-test='username']")).to_be_visible()
    expect(page.locator("[data-test='password']")).to_be_visible()
    expect(page.locator("[data-test='login-button']")).to_be_enabled()

    # Enter credentials
    page.locator("[data-test='username']").fill(settings.TEST_USERNAME)
    page.locator("[data-test='password']").fill(settings.TEST_PASSWORD)

    # Login
    page.locator("[data-test='login-button']").click()

    # Verify successful login
    expect(page).to_have_url(
        __import__("re").compile(r".*/inventory\.html$")
    )

    expect(
        page.locator("[data-test='primary-header']")
    ).to_contain_text("Swag Labs")

    expect(
        page.locator(".inventory_list")
    ).to_be_visible()

    expect(
        page.locator(".inventory_item")
    ).to_have_count(6)
