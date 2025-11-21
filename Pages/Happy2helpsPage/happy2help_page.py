import os
import time

import pytest
from appium.webdriver.common.appiumby import AppiumBy

from Config import global_var
from Pages.BasePage import base_page
from Pages.telegramLoc.telegram_loc import TeleGramLoc
from Pages.BasePage.base_page import BasePage
from Pages.Happy2helpsPage.happy2help_page_loc import Happy2helpPageLoc

class Happy2helpPage(BasePage):
    def __init__(self, driver,logger):
        super().__init__(driver)
        self.log = logger
        self.driver = driver

    def happy2help_sign_in(self,username,password):
        self.log.info("Opened Happy to Helps application")
        phone_number = self.driver.find_element(by=AppiumBy.XPATH, value=Happy2helpPageLoc.txt_inp_phone_number)
        phone_number.send_keys(username)
        self.log.info("Entered the Username")
        pass_word = self.driver.find_element(by=AppiumBy.XPATH, value=Happy2helpPageLoc.txt_inp_password)
        pass_word.send_keys(password)
        time.sleep(2)
        agree_check_box = self.driver.find_element(by=AppiumBy.XPATH, value=Happy2helpPageLoc.checkbox_iagree)
        agree_check_box.click()
        time.sleep(1)
        btn_sign_in = self.driver.find_element(by=AppiumBy.XPATH, value=Happy2helpPageLoc.btn_sign_in)
        btn_sign_in.click()
        time.sleep(3)
        monthly_report_label = self.driver.find_element(by=AppiumBy.XPATH, value=Happy2helpPageLoc.text_label_monthly_report)
        assert monthly_report_label is not None, "Monthly report label not found"

