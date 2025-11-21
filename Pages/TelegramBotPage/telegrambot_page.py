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


    def send_message_sarikabot(self,contact_name,message):
        self.log.info("Opened the Telegram App")
        search_icon_ele = self.driver.find_element(by=AppiumBy.XPATH, value=TeleGramLoc.search_loc)
        assert search_icon_ele is not None, "Search icon not found"
        search_icon_ele.click()
        time.sleep(2)
        self.log.info("Clicked on Search Icon on Telegram App")
        search_text_ele = self.driver.find_element(by=AppiumBy.CLASS_NAME, value=TeleGramLoc.txt_search_box)
        assert search_text_ele is not None, "Search text box not found"
        search_text_ele.send_keys(contact_name)
        time.sleep(2)
        self.log.info("Entered the contact name into search textbox")
        select_contact_ele = self.driver.find_element(by=AppiumBy.CLASS_NAME, value=TeleGramLoc.select_contact)
        assert select_contact_ele is not None, "Contact not found in the search results"
        select_contact_ele.click()
        time.sleep(2)
        self.log.info("Clicked on the contact")
        txt_message_box_ele = self.driver.find_element(by=AppiumBy.XPATH, value=TeleGramLoc.message_textbox)
        assert txt_message_box_ele is not None, "Message text box not found"
        txt_message_box_ele.send_keys("/start")
        time.sleep(1)
        self.log.info("Typed the start message")
        btn_send_ele1 = self.driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value=TeleGramLoc.send_btn)
        assert btn_send_ele1 is not None, "Send button not found"
        btn_send_ele1.click()
        time.sleep(2)
        self.log.info("Clicked on Send button")
        txt_message_box_ele.send_keys(message)
        time.sleep(1)
        self.log.info("Typed the 2nd message")
        btn_send_ele = self.driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value=TeleGramLoc.send_btn)
        assert btn_send_ele is not None, "Send button not found"
        btn_send_ele.click()
        time.sleep(3)
        self.log.info("Clicked on Send button")
        screenshot_name = f"screenshots/response_{contact_name.replace(' ', '_')}_{int(time.time())}.png"
        os.makedirs(os.path.dirname(screenshot_name), exist_ok=True)
        self.driver.save_screenshot(screenshot_name)
        time.sleep(2)
        self.log.info("Taken screenshot after clicking save button")

    def upload_sample_file(self,contact_name):
        search_icon_ele = self.driver.find_element(by=AppiumBy.XPATH, value=TeleGramLoc.search_loc)
        assert search_icon_ele is not None, "Search icon not found"
        search_icon_ele.click()
        time.sleep(2)
        self.log.info("Clicked on Search Icon on Telegram App")
        search_text_ele = self.driver.find_element(by=AppiumBy.CLASS_NAME, value=TeleGramLoc.txt_search_box)
        assert search_text_ele is not None, "Search text box not found"
        search_text_ele.send_keys(contact_name)
        time.sleep(2)
        self.log.info("Entered the contact name into search textbox")
        select_contact_ele = self.driver.find_element(by=AppiumBy.CLASS_NAME, value=TeleGramLoc.select_contact)
        assert select_contact_ele is not None, "Contact not found in the search results"
        select_contact_ele.click()
        time.sleep(2)
        self.log.info("Clicked on the contact")
        attachment_icon_ele = self.driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value=TeleGramLoc.attach_media)
        assert attachment_icon_ele is not None, "Attachment icon not found"
        attachment_icon_ele.click()
        time.sleep(2)
        self.log.info("Clicked on Attach button")
        file_option_ele = self.driver.find_element(by=AppiumBy.XPATH, value=TeleGramLoc.select_file_option)
        assert file_option_ele is not None, "File option not found"
        file_option_ele.click()
        time.sleep(3)
        self.log.info("Clicked on File option")
        select_file_ele = self.driver.find_element(by=AppiumBy.XPATH, value=TeleGramLoc.sample1_file_select)
        select_file_ele.click()
        time.sleep(2)
        self.log.info("Clicked on Sample file")
        send_with_file_ele = self.driver.find_element(by=AppiumBy.XPATH, value=TeleGramLoc.send_1file)
        send_with_file_ele.click()
        time.sleep(2)
        self.log.info("Clicked on send button to send the file")




