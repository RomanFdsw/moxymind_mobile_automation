from appium import webdriver
from appium.options.ios import XCUITestOptions


def create_driver():
    options = XCUITestOptions()
    options.platform_name = "iOS"
    options.automation_name = "XCUITest"
    options.device_name = "iPhone 15 Pro"
    options.platform_version = "17.5"
    options.bundle_id = "com.apple.Preferences"

    return webdriver.Remote("http://127.0.0.1:4723", options=options)