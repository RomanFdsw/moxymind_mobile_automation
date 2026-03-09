import allure
from pages.settings_page import SettingsPage


@allure.title("Open General settings section")
@allure.description("Verify that General settings page can be opened")
def test_open_general(driver):
    page = SettingsPage(driver)
    page.open_general()
    assert page.general_is_opened()


@allure.title("Open Accessibility settings section")
@allure.description("Verify that Accessibility settings page can be opened")
def test_open_accessibility(driver):
    page = SettingsPage(driver)
    page.open_accessibility()
    assert page.accessibility_is_opened()


@allure.title("Open Privacy & Security settings section")
@allure.description("Verify that Privacy settings page can be opened")
def test_open_privacy_security(driver):
    page = SettingsPage(driver)
    page.open_privacy_security()
    assert page.privacy_security_is_opened()