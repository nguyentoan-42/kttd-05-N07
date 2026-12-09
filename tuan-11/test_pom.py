import pytest
from selenium import webdriver
from pages import (
    LoginPage,
    WindowsPage,
    FramesPage,
    NotificationPage,
    RedirectorPage,
    StatusCodesPage,
)


# Pytest Fixture: Mỗi test mở 1 trình duyệt sạch để chạy 3 lần liên tiếp không lỗi
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


# 6.1 Test case - Đăng nhập
def test_login(driver):
    page = LoginPage(driver)
    page.login("tomsmith", "SuperSecretPassword!")
    assert "secure" in driver.current_url


# 6.1 Test case - T6: Windows
def test_t6_windows(driver):
    page = WindowsPage(driver)
    assert page.open_new_tab_and_get_text() == "New Window"


# 6.1 Test case - T7: Nested Frames
def test_t7_frames(driver):
    page = FramesPage(driver)
    assert page.get_middle_text() == "MIDDLE"


# 6.1 Test case - T8: Notification Message
def test_t8_notification(driver):
    page = NotificationPage(driver)
    assert "Action" in page.trigger_and_get_flash()


# 6.1 Test case - T9: Redirector
def test_t9_redirector(driver):
    page = RedirectorPage(driver)
    page.redirect()
    assert "status_codes" in driver.current_url


# 6.1 Test case - T10: Status Codes
def test_t10_status_codes(driver):
    page = StatusCodesPage(driver)
    page.open_code_200()
    assert "200" in driver.current_url