from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SettingsPage:
    GENERAL_CELL = (AppiumBy.IOS_PREDICATE, "type == 'XCUIElementTypeCell' AND name CONTAINS 'General'")
    ACCESSIBILITY_CELL = (AppiumBy.IOS_PREDICATE, "type == 'XCUIElementTypeCell' AND name CONTAINS 'Accessibility'")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_general(self):
        self.wait.until(EC.presence_of_element_located(self.GENERAL_CELL)).click()

    def open_accessibility(self):
        self.wait.until(EC.presence_of_element_located(self.ACCESSIBILITY_CELL)).click()

    def general_is_opened(self):
        return "General" in self.driver.page_source

    def accessibility_is_opened(self):
        return "Accessibility" in self.driver.page_source

    PRIVACY_SECURITY_CELL = (
        AppiumBy.IOS_PREDICATE,
        "type == 'XCUIElementTypeCell' AND name CONTAINS 'Privacy'"
    )

    def open_privacy_security(self):
        self.wait.until(EC.presence_of_element_located(self.PRIVACY_SECURITY_CELL)).click()

    def privacy_security_is_opened(self):
        return "Privacy" in self.driver.page_source