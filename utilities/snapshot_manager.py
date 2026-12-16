from pathlib import Path
import re

from playwright.sync_api import Locator, Page


ROOT_DIR = Path(__file__).resolve().parents[1]
SNAPSHOT_DIR = ROOT_DIR / "snapshots"


class SnapshotManager:
    def __init__(self, page: Page):
        self.page = page
        SNAPSHOT_DIR.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def _validate_name(name: str) -> str:
        if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
            raise ValueError("Snapshot name may contain only letters, numbers, '_' and '-'.")
        return name

    def capture_aria_snapshot(
        self,
        name: str,
        locator: Locator | None = None,
        *,
        overwrite: bool = False,
    ) -> str:
        name = self._validate_name(name)
        snapshot_path = SNAPSHOT_DIR / f"{name}.aria.yml"
        if snapshot_path.exists() and not overwrite:
            raise FileExistsError(
                f"Baseline already exists: {snapshot_path}. "
                "Pass overwrite=True only when intentionally approving a new baseline."
            )

        target = locator if locator is not None else self.page.locator("body")
        snapshot_path.write_text(target.aria_snapshot(), encoding="utf-8")
        return str(snapshot_path)

    def compare_aria_snapshot(
        self,
        name: str,
        locator: Locator | None = None,
    ) -> bool:
        name = self._validate_name(name)
        snapshot_path = SNAPSHOT_DIR / f"{name}.aria.yml"
        if not snapshot_path.exists():
            raise FileNotFoundError(f"Baseline snapshot not found: {snapshot_path}")

        target = locator if locator is not None else self.page.locator("body")
        expected = snapshot_path.read_text(encoding="utf-8")
        actual = target.aria_snapshot()
        if expected != actual:
            raise AssertionError(
                f"ARIA snapshot mismatch: {name}\n"
                f"Expected snapshot: {snapshot_path}\n"
                "Actual snapshot differs from the approved baseline."
            )
        return True
