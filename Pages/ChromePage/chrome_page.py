import os
import time

import pytest
from appium.webdriver.common.appiumby import AppiumBy

from Config import global_var
from Pages.BasePage import base_page
from Pages.telegramLoc.telegram_loc import TeleGramLoc
from Pages.BasePage.base_page import BasePage
from HelperMethods.rp_screenshot import RPHelper
import subprocess

class TelegramBotPage(BasePage):
    def __init__(self, driver,logger):
        super().__init__(driver)
        self.log = logger
        self.driver = driver

    def search_google(self,search_text):
        self.log.info("Searching Google")
        
