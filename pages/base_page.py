from pathlib import Path

from playwright.sync_api import Page, Locator, expect


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    # Locators
    def locator(self, selector: str) -> Locator:
        return self.page.locator(selector)

    # Browser navigation
    def goto(self, url: str):
        self.page.goto(url)

    # User interactions
    def click(self, selector: str):
        self.locator(selector).click()

    def fill(self, selector: str, value: str):
        self.locator(selector).fill(value)

    def press(self, selector: str, key: str):
        self.locator(selector).press(key)

    # Element information
    def text(self, selector: str) -> str:
        return self.locator(selector).inner_text()

    def is_visible(self, selector: str) -> bool:
        return self.locator(selector).is_visible()

    # Existing assertions (preserved)
    def expect_visible(self, selector: str):
        expect(self.locator(selector)).to_be_visible()

    def expect_text(self, selector: str, expected: str):
        expect(self.locator(selector)).to_contain_text(expected)

    # Extended assertions
    def assert_visible(self, selector: str):
        expect(self.locator(selector)).to_be_visible()

    def assert_hidden(self, selector: str):
        expect(self.locator(selector)).to_be_hidden()

    def assert_text(self, selector: str, expected: str):
        expect(self.locator(selector)).to_contain_text(expected)

    def assert_url(self, expected: str):
        expect(self.page).to_have_url(expected)

    def assert_title(self, expected: str):
        expect(self.page).to_have_title(expected)

    def assert_enabled(self, selector: str):
        expect(self.locator(selector)).to_be_enabled()

    def assert_disabled(self, selector: str):
        expect(self.locator(selector)).to_be_disabled()

    def assert_value(self, selector: str, expected: str):
        expect(self.locator(selector)).to_have_value(expected)

    def assert_count(self, selector: str, expected: int):
        expect(self.locator(selector)).to_have_count(expected)

    def assert_attribute(
        self,
        selector: str,
        attribute: str,
        expected: str,
    ):
        expect(self.locator(selector)).to_have_attribute(
            attribute, expected
        )

    # Screenshots
    def screenshot(self, path: str):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.page.screenshot(path=path, full_page=True)
