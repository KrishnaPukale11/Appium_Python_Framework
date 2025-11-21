from appium import webdriver
from appium.options.common import AppiumOptions
from appium.webdriver.common.appiumby import AppiumBy

class TeleGramLoc:
    search_loc = '//android.widget.ImageButton[@content-desc="Search"]/android.widget.ImageView'
    txt_search_box = 'android.widget.EditText'
    select_contact = 'android.view.ViewGroup'
    message_textbox = '//android.widget.EditText[@text="Message"]'
    send_btn = 'Send'
    attach_media = 'Attach media'
    select_file_option = '//android.widget.FrameLayout[@text="File"]'
    sample1_file_select = '//android.widget.TextView[@text="sample2.txt"]'
    send_1file = '//android.widget.Button[@text="Send 1 file"]'
    message_sent_assert_ele = "//*[@text=',TXT filesample1.txt, 29 B']"