from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import (
    LoginLocators,
    WindowsLocators,
    FramesLocators,
    NotificationLocators,
    RedirectorLocators,
    StatusCodesLocators,
)


# 6.2 Page object classes - BasePage (Lớp cha dùng chung)
class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self, url):
        self.driver.get(url)

    # 6.3 Page elements - Hàm bấm nút có chờ sẵn
    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()


# Trang Đăng nhập
class LoginPage(BasePage):
    def login(self, user, pwd):
        self.open("https://the-internet.herokuapp.com/login")
        self.wait.until(EC.visibility_of_element_located(LoginLocators.USERNAME)).send_keys(user)
        self.driver.find_element(*LoginLocators.PASSWORD).send_keys(pwd)
        self.click(LoginLocators.SUBMIT)


# T6: Trang Windows
class WindowsPage(BasePage):
    def open_new_tab_and_get_text(self):
        self.open("https://the-internet.herokuapp.com/windows")
        old_tab = self.driver.current_window_handle
        self.click(WindowsLocators.CLICK_HERE)

        self.wait.until(EC.number_of_windows_to_be(2))
        for tab in self.driver.window_handles:
            if tab != old_tab:
                self.driver.switch_to.window(tab)
                break

        return self.wait.until(EC.visibility_of_element_located(WindowsLocators.HEADING)).text


# T7: Trang Nested Frames
class FramesPage(BasePage):
    def get_middle_text(self):
        self.open("https://the-internet.herokuapp.com/nested_frames")
        self.driver.switch_to.frame("frame-top")
        self.driver.switch_to.frame("frame-middle")
        text = self.driver.find_element(*FramesLocators.CONTENT).text
        self.driver.switch_to.default_content()
        return text


# T8: Trang Notification Message
class NotificationPage(BasePage):
    def trigger_and_get_flash(self):
        self.open("https://the-internet.herokuapp.com/notification_message")
        self.click(NotificationLocators.CLICK_HERE)
        return self.wait.until(EC.visibility_of_element_located(NotificationLocators.FLASH)).text


# T9: Trang Redirector
class RedirectorPage(BasePage):
    def redirect(self):
        self.open("https://the-internet.herokuapp.com/redirector")
        self.click(RedirectorLocators.REDIRECT_LINK)
        self.wait.until(EC.url_contains("status_codes"))


# T10: Trang Status Codes
class StatusCodesPage(BasePage):
    def open_code_200(self):
        self.open("https://the-internet.herokuapp.com/status_codes")
        self.click(StatusCodesLocators.LINK_200)
        self.wait.until(EC.url_contains("200"))