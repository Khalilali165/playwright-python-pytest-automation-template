import pytest
from playwright.sync_api import Page, expect

from utilities.snapshot_manager import SnapshotManager


@pytest.mark.ui
@pytest.mark.regression
def test_saucedemo_aria_snapshot_matches_approved_baseline(page: Page):
    page.goto("/")
    expect(page.locator("[data-test='username']")).to_be_visible()

    manager = SnapshotManager(page)
    assert manager.compare_aria_snapshot("saucedemo_login") is True
