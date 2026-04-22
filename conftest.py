from __future__ import annotations

import allure
import allure_commons
import pytest
from selene import support
from selene.support.shared import browser
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions

import config


@pytest.fixture(scope='function', autouse=True)
def browser_management():
    browser.config.base_url = config.settings.base_url
    browser.config.timeout = config.settings.timeout
    browser.config.save_page_source_on_failure = config.settings.save_page_source_on_failure
    browser.config._wait_decorator = support._logging.wait_with(
        context=allure_commons._allure.StepContext
    )

    options = ChromeOptions()
    options.browser_version = config.settings.browser_version
    options.set_capability('selenoid:options', {'enableVNC': True, 'enableVideo': False})

    browser.config.driver = webdriver.Remote(
        command_executor=config.settings.driver_remote_url,
        options=options
    )

    browser.config.driver.set_window_size(
        config.settings.window_width,
        config.settings.window_height
    )

    yield browser

    if not config.settings.hold_browser_open:
        browser.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    result = outcome.get_result()

    if result.when == 'call' and result.failed:
        if hasattr(browser, 'config') and hasattr(browser.config, 'last_screenshot'):
            last_screenshot = browser.config.last_screenshot
            if last_screenshot:
                allure.attach.file(last_screenshot, name='screenshot', attachment_type=allure.attachment_type.PNG)