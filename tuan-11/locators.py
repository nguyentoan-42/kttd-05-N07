from selenium.webdriver.common.by import By


# 6.4 Locators - Lưu toàn bộ địa chỉ tìm phần tử của từng trang
class LoginLocators:
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")


class WindowsLocators:
    CLICK_HERE = (By.LINK_TEXT, "Click Here")
    HEADING = (By.TAG_NAME, "h3")


class FramesLocators:
    CONTENT = (By.ID, "content")


class NotificationLocators:
    FLASH = (By.ID, "flash")
    CLICK_HERE = (By.LINK_TEXT, "Click here")


class RedirectorLocators:
    REDIRECT_LINK = (By.ID, "redirect")


class StatusCodesLocators:
    LINK_200 = (By.LINK_TEXT, "200")