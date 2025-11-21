from selenium.webdriver.support.wait import WebDriverWait

import os
import time

import pytest
from appium.options.common import AppiumOptions

from HelperMethods.rp_screenshot import RPHelper
from desiredCaps import desired_caps

from Pages.telegramLoc.telegram_loc import TeleGramLoc
from Pages.Happy2helpsPage.happy2help_page_loc import Happy2helpPageLoc

class BasePage:
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 60)
        self.telegramlocator = TeleGramLoc
        self.rphelper = RPHelper
        self.h2hloc = Happy2helpPageLoc


def take_screenshot(self, file_name=None):
    """
    Capture and save a screenshot as a Base64 string.
    """
    if file_name:
        self.driver.save_screenshot(file_name)
    return self.driver.get_screenshot_as_base64()