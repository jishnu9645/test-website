
import pytest
from pathlib import Path


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")

        if driver:
            screenshot_dir = Path(__file__).parent / "screenshots"
            screenshot_dir.mkdir(exist_ok=True)
            screenshot_path = screenshot_dir / f"{item.name}.png"
            driver.save_screenshot(str(screenshot_path))

            from pytest_html import extras

            report.extras = getattr(report, "extras", []) + [
                extras.image(screenshot_path.as_uri(), mime_type="image/png"),
                extras.url(screenshot_path.as_uri(), name="Open full screenshot"),
            ]