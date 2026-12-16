
import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from config import settings


@pytest.mark.ui
@pytest.mark.smoke
def test_login_success(page):
    assert settings.TEST_USERNAME, (
        "TEST_USERNAME is missing. Configure it in your .env file."
    )
    assert settings.TEST_PASSWORD, (
        "TEST_PASSWORD is missing. Configure it in your .env file."
    )

    login = LoginPage(page)
    login.open()
    login.login(settings.TEST_USERNAME, settings.TEST_PASSWORD)

    expect(page).to_have_url(
        __import__("re").compile(r".*/inventory\.html$")
    )
    expect(page.get_by_text("Products")).to_be_visible()
