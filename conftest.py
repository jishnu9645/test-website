# import os
# from pathlib import Path
# import pytest
#
#
# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     outcome = yield
#     report = outcome.get_result()
#
#     if report.when in ("setup", "call") and report.failed:
#         driver = item.funcargs.get("driver")
#         if driver is None:
#             return
#
#         folder = Path(item.config.rootpath) / "screenshots"
#         folder.mkdir(exist_ok=True)
#         path = folder / f"{item.name}_{report.when}.png"
#
#         driver.save_screenshot(str(path))
#         print("\nScreenshot saved:", path.resolve())
#
#         try:
#             import pytest_html
#             extras = getattr(report, "extras", [])
#             extras.append(
#                 pytest_html.extras.png(driver.get_screenshot_as_base64())
#             )
#             report.extras = extras
#         except ImportError:
#             pass

# import pytest
# from pathlib import Path
#
#
# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     outcome = yield
#     report = outcome.get_result()
#
#     if report.when == "call" and report.failed:
#
#         driver = item.funcargs.get("driver")
#
#         if driver:
#
#             screenshot_dir = Path(__file__).parent / "screenshots"
#             screenshot_dir.mkdir(exist_ok=True)
#
#             screenshot_path = screenshot_dir / f"{item.name}.png"
#
#             driver.save_screenshot(str(screenshot_path))
#
#             print("Screenshot Saved:", screenshot_path)
#
#             if hasattr(report, "extras"):
#                 from pytest_html import extras
#
#                 report.extras.append(
#                     extras.image(str(screenshot_path))
#                 )


#
# import pytest
# from pathlib import Path
#
#
# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     outcome = yield
#     report = outcome.get_result()
#
#     if report.when == "call" and report.failed:
#         driver = item.funcargs.get("driver")
#
#         if driver:
#             screenshot_dir = Path(__file__).parent / "screenshots"
#             screenshot_dir.mkdir(exist_ok=True)
#             screenshot_path = screenshot_dir / f"{item.name}.png"
#             driver.save_screenshot(str(screenshot_path))
#
#             from pytest_html import extras
#
#             image = extras.image(driver.get_screenshot_as_base64())
#             report.extras = getattr(report, "extras", []) + [image]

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