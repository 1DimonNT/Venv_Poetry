from __future__ import annotations

import allure
import pytest

from pages import demoqa_text_box


@allure.suite('DemoQA Text Box')
@allure.tag('ui', 'smoke')
@pytest.mark.ui
@pytest.mark.smoke
class TestDemoQaTextBox:

    @allure.title('Fill all fields and verify results')
    def test_fill_all_fields__should_display_correct_data(self):

        test_data = {
            'full_name': 'John Doe',
            'email': 'john.doe@example.com',
            'current_address': '123 Main St',
            'permanent_address': '456 Oak Ave'
        }

        demoqa_text_box.open() \
            .fill_full_name(test_data['full_name']) \
            .fill_email(test_data['email']) \
            .fill_current_address(test_data['current_address']) \
            .fill_permanent_address(test_data['permanent_address']) \
            .submit() \
            .should_have_name(test_data['full_name']) \
            .should_have_email(test_data['email'])