from typing import Any, Dict

cap: Dict[str, Any] ={
    "platformName": "Android",
  "appium:platformVersion": "14.0",
  "appium:deviceName": "emulator-5554",
  "appium:automationName": "UiAutomator2",
  "appium:appPackage": "org.telegram.messenger",
  "appium:appActivity": "org.telegram.messenger.DefaultIcon",
  "appium:noReset": True
}

# Chrome Browser Capabilities
chrome_cap: Dict[str, Any] = {
    "platformName": "Android",
    "appium:platformVersion": "14.0",
    "appium:deviceName": "emulator-5554",
    "appium:automationName": "UiAutomator2",
    "browserName": "Chrome",
    "appium:noReset": True
    
}


# happy2helps Browser Capabilities
happy2helps_cap: Dict[str, Any] = {
    "platformName": "Android",
    "appium:platformVersion": "14.0",
    "appium:deviceName": "emulator-5554",
    "appium:automationName": "UiAutomator2",
    "appium:appPackage": "mob1.happytohelps.com",
    "appium:appActivity": "com.happytohelps.MainActivity",
    "appium:noReset": True
}
