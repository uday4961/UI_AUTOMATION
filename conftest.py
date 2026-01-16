# conftest.py
import pytest
import yaml
import os
import logging
import time
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

import pytest_html
import allure


# ── Logger ───────────────────────────────────────────────────────────────
logger = logging.getLogger(__name__)


# ── Load configuration ───────────────────────────────────────────────────
with open("config.yaml", "r") as f:
    config = yaml.safe_load(f)

ROOT = os.path.dirname(os.path.abspath(__file__))

for folder in [
    config["paths"]["screenshots"],
    config["paths"]["logs"],
    config["paths"]["reports"]
]:
    os.makedirs(os.path.join(ROOT, folder), exist_ok=True)


# ── Screenshot Utility ───────────────────────────────────────────────────
def save_screenshot(driver, name):
    ts = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
    path = os.path.join(
        ROOT,
        config["paths"]["screenshots"],
        f"{name}_{ts}.png"
    )
    driver.save_screenshot(path)
    logger.error(f"📸 SCREENSHOT SAVED → {path}")
    return path


# ── Session Metadata (HTML + Allure) ─────────────────────────────────────
def pytest_configure(config):
    if hasattr(config, "_metadata"):
        config._metadata["Project"] = "Practice Form Automation"
        config._metadata["Tester"] = "Uday Kumar"
        config._metadata["Browser"] = "Chrome"
        config._metadata["Environment"] = "QA"


def pytest_html_report_title(report):
    report.title = "Practice Form Automation Test Report"


# ── Driver Fixture ───────────────────────────────────────────────────────
@pytest.fixture(scope="class")
def driver(request):
    options = webdriver.ChromeOptions()

    if config["browser"]["headless"]:
        options.add_argument("--headless=new")

    if config["browser"]["window_size"] == "maximized":
        options.add_argument("--start-maximized")

    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(
        service=ChromeService(ChromeDriverManager().install()),
        options=options
    )

    driver.implicitly_wait(config["timeouts"]["implicit_wait"])
    request.cls.driver = driver

    yield driver

    driver.quit()
    logger.info(f"🧹 Browser closed for class: {request.cls.__name__}")


# ── Reset Browser Before Each Test ───────────────────────────────────────
@pytest.fixture(autouse=True)
def reset_browser_state(driver):
    driver.get("about:blank")
    driver.delete_all_cookies()
    yield


# ── STEP TRACKING FIXTURE ────────────────────────────────────────────────
@pytest.fixture
def test_steps(request):
    request.node.steps = []
    request.node.failed_step = None
    return request.node


def step(request, description):
    request.steps.append(description)
    logger.info(f"🧪 STEP: {description}")
    with allure.step(description):
        pass


# ── TEST START LOG ───────────────────────────────────────────────────────
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_call(item):
    item._start_time = time.time()

    logger.info("\n" + "=" * 60)
    logger.info(f"🧪 TEST STARTED : {item.nodeid}")
    logger.info("=" * 60)

    yield


@pytest.hookimpl(tryfirst=True)
def pytest_runtest_logreport(report):
    if report.when == "call":
        status = "PASSED" if report.passed else "FAILED"
        emoji = "✅" if report.passed else "❌"

        logger.info("\n" + "-" * 60)
        logger.info(f"{emoji} TEST {status}")
        logger.info(f"Test Case : {report.nodeid}")
        logger.info(f"Duration  : {round(report.duration, 2)} seconds")

        if report.failed:
            logger.error("Failure Reason:")
            logger.error(report.longrepr)

        logger.info("-" * 60 + "\n")



# ── TEST RESULT + HTML + ALLURE ──────────────────────────────────────────
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    setattr(item, "rep_" + rep.when, rep)

    if rep.when == "call":
        duration = round(time.time() - item._start_time, 2)

        logger.info("\n" + "=" * 25 + " TEST RESULT " + "=" * 25)
        logger.info(f"Test Name   : {item.name}")
        logger.info(f"Duration    : {duration} seconds")

        extra = getattr(rep, "extra", [])

        # ── Attach steps (HTML) ───────────────────────────────
        if hasattr(item, "steps"):
            html_steps = []
            for s in item.steps:
                if s == getattr(item, "failed_step", None):
                    html_steps.append(
                        f"❌ <span style='color:red;font-weight:bold'>{s}</span>"
                    )
                else:
                    html_steps.append(f"✅ {s}")

            extra.append(
                pytest_html.extras.html(
                    "<br>".join(html_steps),
                    name="Test Steps"
                )
            )

        # ── Attach logs (HTML) ────────────────────────────────
        log_path = os.path.join("logs", "execution.log")
        if os.path.exists(log_path):
            extra.append(
                pytest_html.extras.text(
                    open(log_path, "r", encoding="utf-8").read(),
                    name="Execution Logs"
                )
            )

        if rep.passed:
            logger.info("Status      : ✅ PASS")
        else:
            logger.error("Status      : ❌ FAIL")
            logger.error(rep.longrepr)

            # Screenshot (HTML + Allure)
            driver = None
            if hasattr(item.cls, "driver"):
                driver = item.cls.driver
            elif "driver" in item.funcargs:
                driver = item.funcargs["driver"]

            if driver:
                screenshot_path = save_screenshot(
                    driver,
                    f"FAIL_{item.name.replace('[', '_').replace(']', '')}"
                )

                # HTML attachment
                extra.append(pytest_html.extras.image(screenshot_path))

                # Allure attachment
                allure.attach.file(
                    screenshot_path,
                    name="Failure Screenshot",
                    attachment_type=allure.attachment_type.PNG
                )

        rep.extra = extra
        logger.info("=" * 65)
