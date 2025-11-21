from appium.webdriver.common.appiumby import AppiumBy

class Happy2helpPageLoc:
    txt_inp_phone_number = '//android.widget.EditText[@text="Phone number"]'
    txt_inp_password = '//android.widget.EditText[@text="Password"]'
    checkbox_iagree = '//android.view.ViewGroup[@content-desc="Agree to the terms and conditions"]/android.view.ViewGroup'
    btn_sign_in = '//android.view.ViewGroup[@content-desc="SIGN IN"]/android.view.View'
    btn_continue_otp = 'android.view.ViewGroup'
    btn_sign_up = '//android.view.ViewGroup[@content-desc="SIGN UP"]/android.view.View'
    text_label_monthly_report = '//android.widget.TextView[@text="Monthly Reports"]'