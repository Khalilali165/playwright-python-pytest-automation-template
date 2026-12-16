from pathlib import Path
import logging
import pytest
from config import settings

ROOT = Path(__file__).resolve().parent

for folder in ("reports", "screenshots", "videos", "traces", "logs", "allure-results"):
    (ROOT / folder).mkdir(exist_ok=True)

logging.basicConfig(
    filename=ROOT / "logs" / "automation.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s - %(message)s",
)


@pytest.fixture(scope="session")
def browser_type_launch_args():
    return {
        "headless": settings.HEADLESS
    }



@pytest.fixture(scope="session")
def base_url():
    return settings.BASE_URL


@pytest.fixture
def context(browser, request):
    context = browser.new_context(
        base_url=settings.BASE_URL,
        viewport={"width": 1440, "height": 900},
        record_video_dir=str(ROOT / "videos"),
    )

    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    yield context

    test_report = getattr(request.node, "rep_call", None)
    if test_report and test_report.failed:
        safe_name = "".join(
            char if char.isalnum() or char in "-_" else "_"
            for char in request.node.nodeid
        )
        trace_path = ROOT / "traces" / f"{safe_name}.zip"
        try:
            context.tracing.stop(path=str(trace_path))
            try:
                import allure
                allure.attach.file(
                    str(trace_path),
                    name="Playwright Trace",
                    attachment_type="application/zip",
                )
            except ImportError:
                pass
        except Exception:
            logging.exception("Could not save Playwright trace")
    else:
        context.tracing.stop()

    context.close()


@pytest.fixture
def page(context):
    page = context.new_page()
    page.set_default_timeout(settings.DEFAULT_TIMEOUT)
    page.set_default_navigation_timeout(settings.NAVIGATION_TIMEOUT)
    yield page
    page.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            path = ROOT / "screenshots" / f"{item.name}.png"
            try:
                page.screenshot(path=str(path), full_page=True)
                try:
                    import allure
                    allure.attach.file(
                        str(path),
                        name="Failure screenshot",
                        attachment_type=allure.attachment_type.PNG,
                    )
                except ImportError:
                    pass
            except Exception:
                logging.exception("Could not capture failure screenshot")
