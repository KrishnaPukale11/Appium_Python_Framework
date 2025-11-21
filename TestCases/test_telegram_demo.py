import pytest

from Pages.BasePage import base_page
from TestData.testdata import TestData
from TestCases.basetest import BaseTest


class TestTelegramDemo(BaseTest):

    # @pytest.mark.parametrize("contact_name, message", [
    #     (TestData.contact_name, TestData.message),
    # ])
    def test_send_message(self,load_pages):
        self.telegramBotPage.send_message_sarikabot(TestData.contact_name,TestData.message)

    def test_upload_sample_file(self,load_pages):
        self.telegramBotPage.upload_sample_file(TestData.contact_name)






