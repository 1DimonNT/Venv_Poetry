from __future__ import annotations

import allure
from selene import have
from selene.support.shared import browser


class DemoQaTextBoxPage:

    def __init__(self):
        self.url = '/text-box'
        self._full_name = browser.element('#userName')
        self._email = browser.element('#userEmail')
        self._current_address = browser.element('#currentAddress')
        self._permanent_address = browser.element('#permanentAddress')
        self._submit = browser.element('#submit')
        self._output_name = browser.element('#name')
        self._output_email = browser.element('#email')

    @allure.step('Open Text Box page')
    def open(self) -> DemoQaTextBoxPage:
        browser.open(self.url)
        return self

    @allure.step('Fill full name: {full_name}')
    def fill_full_name(self, full_name: str) -> DemoQaTextBoxPage:
        self._full_name.type(full_name)
        return self

    @allure.step('Fill email: {email}')
    def fill_email(self, email: str) -> DemoQaTextBoxPage:
        self._email.type(email)
        return self

    @allure.step('Fill current address: {address}')
    def fill_current_address(self, address: str) -> DemoQaTextBoxPage:
        self._current_address.type(address)
        return self

    @allure.step('Fill permanent address: {address}')
    def fill_permanent_address(self, address: str) -> DemoQaTextBoxPage:
        self._permanent_address.type(address)
        return self

    @allure.step('Click Submit')
    def submit(self) -> DemoQaTextBoxPage:
        self._submit.click()
        return self

    @allure.step('Check name: {expected_name}')
    def should_have_name(self, expected_name: str) -> DemoQaTextBoxPage:
        self._output_name.should(have.text(f'Name:{expected_name}'))
        return self

    @allure.step('Check email: {expected_email}')
    def should_have_email(self, expected_email: str) -> DemoQaTextBoxPage:
        self._output_email.should(have.text(f'Email:{expected_email}'))
        return self


demoqa_text_box = DemoQaTextBoxPage()