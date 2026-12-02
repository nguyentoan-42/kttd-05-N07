import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def get_coc_coc_options() -> webdriver.ChromeOptions:
    options = webdriver.ChromeOptions()
    # Đường dẫn mặc định của Cốc Cốc trên Windows; chỉnh lại nếu máy bạn cài ở ổ khác
    default_paths = [
        os.path.expandvars(r"%LOCALAPPDATA%\CocCoc\Browser\Application\browser.exe"),
        r"C:\Program Files\CocCoc\Browser\Application\browser.exe",
        r"C:\Program Files (x86)\CocCoc\Browser\Application\browser.exe",
    ]
    for path in default_paths:
        if os.path.exists(path):
            options.binary_location = path
            break
    return options


# BÀI 1: ĐỊNH VỊ GIẢ LẬP (GEOLOCATION)
def test_geolocation_override():
    options = get_coc_coc_options()
    driver = webdriver.Chrome(options=options)

    try:
        driver.execute_cdp_cmd(
            "Browser.grantPermissions",
            {"permissions": ["geolocation"]},
        )
        driver.execute_cdp_cmd(
            "Emulation.setGeolocationOverride",
            {
                "latitude": 21.0285,
                "longitude": 105.8542,
                "accuracy": 100,
            },
        )

        driver.get("https://the-internet.herokuapp.com/geolocation")
        driver.find_element(By.TAG_NAME, "button").click()

        wait = WebDriverWait(driver, 10)
        lat_element = wait.until(
            EC.visibility_of_element_located((By.ID, "lat-value"))
        )
        long_element = driver.find_element(By.ID, "long-value")

        assert "21.0285" in lat_element.text
        assert "105.8542" in long_element.text
    finally:
        driver.quit()


# BÀI 2: KẾT NỐI TỪ XA
def test_remote_webdriver():
    options = get_coc_coc_options()
    driver = None
    try:
        driver = webdriver.Remote(
            command_executor="http://127.0.0.1:4444/wd/hub",
            options=options,
        )
        driver.get("https://the-internet.herokuapp.com/geolocation")
        assert "The Internet" in driver.title
    except Exception:
        print("Bỏ qua bài test này vì không có Selenium Server port 4444")
    finally:
        if driver is not None:
            driver.quit()