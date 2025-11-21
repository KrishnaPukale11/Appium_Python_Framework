import os
import time

import pytest
from appium.options.common import AppiumOptions
from requests import request

from desiredCaps import desired_caps
from desiredCaps.desired_caps import chrome_cap
from desiredCaps.desired_caps import happy2helps_cap
from Pages.TelegramBotPage.telegrambot_page import TelegramBotPage
from Pages.telegramLoc.telegram_loc import TeleGramLoc
from HelperMethods.rp_screenshot import RPHelper
from Pages.Happy2helpsPage.happy2help_page import Happy2helpPage

from appium import webdriver

class BaseTest:
    @pytest.fixture(autouse=True)
    def init_driver(self,request,rp_logger):
        # headless = request.config.getoption("--headless")
        self.url ='http://localhost:4723'
        self.log = rp_logger

        is_browser_test = request.node.get_closest_marker("browser") is not None
        cap = happy2helps_cap if is_browser_test else desired_caps.happy2helps_cap
        options = AppiumOptions().load_capabilities(cap)
        self.driver = webdriver.Remote(self.url, options=options)

        # if not is_browser_test:
        #     os.system('adb shell am start -n org.telegram.messenger/org.telegram.messenger.DefaultIcon')
        #     time.sleep(5)
        # yield self.driver
        # if not is_browser_test:
        #     os.system("adb shell am force-stop org.telegram.messenger")
        # self.driver.quit()

        if not is_browser_test:
            # Launch the new app using adb
            os.system('adb shell am start -n mob1.happytohelps.com/com.happytohelps.MainActivity')
            time.sleep(5)
        yield self.driver
        if not is_browser_test:
            # Force-stop the new app
            os.system("adb shell am force-stop mob1.happytohelps.com")

    @pytest.fixture()
    def load_pages(self):
        self.telegramloc = TeleGramLoc
        self.telegramBotPage = TelegramBotPage(self.driver,self.log)
        self.happy2helpPage = Happy2helpPage(self.driver,self.log)


