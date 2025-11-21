import pytest

from Pages.BasePage import base_page
from TestData.testdata import TestData
from TestCases.basetest import BaseTest
from Pages.Happy2helpsPage.happy2help_page import Happy2helpPage

class TestHappy2Helps(BaseTest):

    def test_open_happy2helps(self,load_pages):
        self.happy2helpPage.happy2help_sign_in(TestData.h2h_phone_number, TestData.h2h_password)

