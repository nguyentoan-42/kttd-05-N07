import re    # Thư viện biểu thức chính quy (regex) để khớp và trích xuất chuỗi (như mã đơn hàng, tồn kho)
from urllib.parse import parse_qs, urlparse    # Phân tích URL thành path và query params (dạng dict)

import pytest
from selenium.webdriver import ActionChains
from selenium import webdriver
from selenium.common.exceptions import (
    NoSuchElementException,
    StaleElementReferenceException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


BASE_URL = "http://localhost:5173"
STAFF_USERNAME = "staff"
STAFF_PASSWORD = "123123"
CUSTOMER_NAME = "user1"
CUSTOMER_USERNAME = "user1"
CUSTOMER_PASSWORD = "123456"
CUSTOMER_EMAIL = "user1@gmail.com"
CUSTOMER_PHONE = "0987654321"
CUSTOMER_ADDRESS = "Hà Nội"
SECOND_SAMSUNG_NAME = "Samsung Galaxy Z Flip7 5G"
WAIT_SECONDS = 12
HISTORY_CARD = "main .card.shadow-sm.mb-4"  # CSS selector trỏ tới từng thẻ đơn hàng trong lịch sử đơn


def wait_for(driver, condition, timeout=WAIT_SECONDS, message=""):
    # Hàm tiện ích chờ một điều kiện WebDriverWait thỏa mãn, tự bỏ qua StaleElementReferenceException
    return WebDriverWait(
        driver,
        timeout,
        ignored_exceptions=(StaleElementReferenceException,),
    ).until(condition, message)


def wait_for_path(driver, path, query=None):
    # Hàm chờ URL hiện tại khớp với đường dẫn (path) và tùy chọn tham số truy vấn (query)
    def matches_url(current_driver):
        parsed = urlparse(current_driver.current_url)
        if parsed.path != path:
            return False
        if query is not None and parse_qs(parsed.query) != query:
            return False
        return True

    return wait_for(driver, matches_url, message=f"Expected path: {path}")


def wait_for_product_page(driver, product_name):
    # Hàm chờ trang chi tiết sản phẩm (/products/<id>) tải xong và hiển thị đúng tên sản phẩm
    wait_for(
        driver,
        lambda current_driver: re.fullmatch(
            r"/products/[^/]+", urlparse(current_driver.current_url).path
        )
        and current_driver.find_element(
            By.CSS_SELECTOR, ".detail-info-box h1"
        ).text
        == product_name,
        message=f"Expected product page: {product_name}",
    )


def find(driver, selector):
    # Hàm tìm và trả về phần tử DOM theo CSS selector sau khi chờ phần tử xuất hiện
    return wait_for(
        driver,
        lambda current_driver: current_driver.find_element(By.CSS_SELECTOR, selector),
        message=f"Element not found: {selector}",
    )


def click(driver, selector):
    # Hàm chờ phần tử theo CSS selector có thể click rồi di chuột tới và bấm click
    def click_when_ready(current_driver):
        button = EC.element_to_be_clickable((By.CSS_SELECTOR, selector))(
            current_driver
        )
        if not button:
            return False
        ActionChains(current_driver).move_to_element(button).click().perform()
        return True

    wait_for(driver, click_when_ready, message=f"Cannot click: {selector}")


def click_element(driver, element):
    # Hàm bấm click trực tiếp vào một WebElement đã lấy được bằng ActionChains
    ActionChains(driver).move_to_element(element).click().perform()


def click_text(driver, tag, label, root=None):
    # Hàm tìm phần tử theo thẻ HTML và nội dung chữ khớp label (đang bật) rồi bấm click
    def try_click(_):
        for element in (root or driver).find_elements(By.TAG_NAME, tag):
            if element.text.strip() == label and element.is_enabled():
                click_element(driver, element)
                return True
        return False

    wait_for(driver, try_click, message=f"Cannot click <{tag}>: {label}")


def click_button(driver, label, root=None):
    # Hàm bấm nút <button> theo nhãn hiển thị (tùy chọn giới hạn trong phần tử gốc root)
    click_text(driver, "button", label, root)


def click_link(driver, label, root=None):
    # Hàm bấm liên kết <a> theo nhãn hiển thị (tùy chọn giới hạn trong phần tử gốc root)
    click_text(driver, "a", label, root)


def has_button(root, label):
    # Hàm kiểm tra xem trong phạm vi root có tồn tại nút <button> nào mang nhãn label hay không
    return any(
        button.text.strip() == label
        for button in root.find_elements(By.TAG_NAME, "button")
    )


def accept_alert(driver, expected_text):
    # Hàm chờ hộp thoại alert xuất hiện, kiểm tra nội dung khớp expected_text và bấm OK
    alert = wait_for(driver, EC.alert_is_present())
    assert expected_text in alert.text
    alert.accept()


def fill(driver, selector, value):
    # Hàm xóa nội dung hiện tại của ô nhập liệu theo selector và điền giá trị value mới
    field = find(driver, selector)
    field.clear()
    field.send_keys(value)


def wait_for_toast(driver, text):
    # Hàm chờ thông báo toast xuất hiện trong #toastContainer có chứa chuỗi text
    def toast_is_visible(current_driver):
        return any(
            text.lower() in toast.text.lower()
            for toast in current_driver.find_elements(
                By.CSS_SELECTOR, "#toastContainer .toast"
            )
        )

    wait_for(driver, toast_is_visible, timeout=5, message=f"Toast not found: {text}")


def card_with_text(driver, selector, text):
    # Hàm tìm thẻ card khớp CSS selector có chứa nội dung text, hoặc báo lỗi nếu không thấy
    for card in driver.find_elements(By.CSS_SELECTOR, selector):
        if text in card.text:
            return card
    raise NoSuchElementException(f"Card not found: {text}")


def order_id_from_history_card(card):
    # Hàm trích xuất mã đơn hàng gồm 13 chữ số từ nội dung thẻ lịch sử đơn hàng
    match = re.search(r"Đơn hàng #(\d{13})(?!\d)", card.text)
    assert match, f"Could not find order number in: {card.text}"
    return match.group(1)


def catalog_card_for(driver, product_name):
    # Hàm tìm thẻ sản phẩm (.product-card) trên danh mục có tên trùng khớp product_name
    for card in driver.find_elements(By.CSS_SELECTOR, ".product-card"):
        name = card.find_element(By.CSS_SELECTOR, ".product-name").text.strip()
        if name == product_name:
            return card
    raise NoSuchElementException(f"Product not found: {product_name}")


def click_in_card(driver, product_name, selector):
    # Hàm tìm card của sản phẩm product_name rồi bấm vào phần tử con khớp selector bên trong card
    def try_click(current_driver):
        card = catalog_card_for(current_driver, product_name)
        click_element(
            current_driver, card.find_element(By.CSS_SELECTOR, selector)
        )
        return True

    wait_for(driver, try_click, message=f"Cannot click {selector}: {product_name}")


def cart_item_quantity(driver, product_name):
    # Hàm lấy chuỗi số lượng hiện tại của một sản phẩm trên trang giỏ hàng
    card = card_with_text(driver, "main .card", product_name)
    return card.find_element(
        By.XPATH, ".//button[normalize-space(.)='+']/preceding-sibling::span"
    ).text


def version_buttons(driver):
    # Hàm lấy danh sách các nút chọn phiên bản dung lượng trên trang chi tiết sản phẩm
    option_groups = driver.find_elements(
        By.CSS_SELECTOR, ".detail-info-box .detail-options"
    )
    return option_groups[0].find_elements(By.CSS_SELECTOR, "button.option-btn")


def version_button(driver, capacity):
    # Hàm tìm nút phiên bản có chứa mức dung lượng capacity (ví dụ: 256GB, 512GB)
    for button in version_buttons(driver):
        if capacity in button.text:
            return button
    raise NoSuchElementException(f"Version not found: {capacity}")


def choose_version(driver, capacity):
    # Hàm bấm chọn phiên bản dung lượng capacity và chờ trạng thái aria-pressed thành "true"
    click_element(driver, version_button(driver, capacity))
    wait_for(
        driver,
        lambda current_driver: version_button(current_driver, capacity).get_attribute(
            "aria-pressed"
        )
        == "true",
        message=f"Version not selected: {capacity}",
    )


def color_buttons(driver):
    # Hàm lấy danh sách các nút chọn màu sắc sản phẩm trên trang chi tiết
    return driver.find_elements(
        By.CSS_SELECTOR, ".detail-options button.option-btn[aria-label]"
    )


def select_available_variant(driver):
    # Hàm duyệt các tổ hợp phiên bản và màu sắc để chọn biến thể còn hàng, kích hoạt nút mua
    for index in range(len(version_buttons(driver))):
        click_element(driver, version_buttons(driver)[index])
        for color in color_buttons(driver):
            click_element(driver, color)
            if find(driver, ".detail-buy-btn").is_enabled():
                return True
    return False


def buy_now(driver):
    # Hàm bấm nút mua ngay (.detail-buy-btn) khi đang kích hoạt và chờ toast thêm vào giỏ
    click(driver, ".detail-buy-btn:enabled")
    wait_for_toast(driver, "vào giỏ")


def login(driver, account, password, home_path):
    # Hàm đăng nhập vào hệ thống bằng tài khoản/mật khẩu, xác nhận alert và chờ tới home_path
    wait_for_path(driver, "/login")
    fill(driver, 'input[name="account"]', account)
    fill(driver, 'input[name="password"]', password)
    login_button = wait_for(
        driver,
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//form[.//input[@name='account']]//button[@type='submit']",
            )
        ),
    )
    login_button.click()
    accept_alert(driver, "Đăng nhập thành công")
    wait_for_path(driver, home_path)


def logout(driver):
    # Hàm bấm đăng xuất, xác nhận hộp thoại cảnh báo và chờ chuyển về trang /login
    click_button(driver, "Đăng xuất")
    accept_alert(driver, "Bạn có chắc muốn đăng xuất không?")
    wait_for_path(driver, "/login")


def open_cart(driver):
    # Hàm mở trang giỏ hàng (/cart) thông qua nút "Xem giỏ hàng" trên #cartMiniPanel
    click_button(driver, "Xem giỏ hàng", find(driver, "#cartMiniPanel"))
    wait_for_path(driver, "/cart")


def go_to_checkout(driver):
    # Hàm bấm liên kết đi tới trang thanh toán (/checkout) và chờ chuyển trang
    checkout_link = wait_for(
        driver,
        EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[href="/checkout"]')),
    )
    checkout_link.click()
    wait_for_path(driver, "/checkout")


def add_samsung_to_cart(driver):
    # Hàm tìm kiếm "samsung", chọn sản phẩm thứ 2 (Samsung Galaxy Z Flip7 5G) và thêm vào giỏ khi chưa đăng nhập
    driver.get(BASE_URL)
    wait_for_path(driver, "/")
    fill(driver, ".navbar-search-input", "samsung")
    click_button(driver, "Tìm")
    wait_for_path(driver, "/products", {"search": ["samsung"]})

    def click_second_samsung(current_driver):
        cards = current_driver.find_elements(By.CSS_SELECTOR, ".product-card")
        if len(cards) < 2:
            return False

        card = cards[1]
        name = card.find_element(By.CSS_SELECTOR, ".product-name").text.strip()
        if name != SECOND_SAMSUNG_NAME:
            return False

        buy_button = card.find_element(By.CSS_SELECTOR, "button.buy-btn")
        if not buy_button.is_enabled():
            return False

        ActionChains(current_driver).move_to_element(buy_button).click().perform()
        return name

    product_name = wait_for(
        driver,
        click_second_samsung,
        message="Second Samsung product was not buyable",
    )
    wait_for_product_page(driver, product_name)
    if not find(driver, ".detail-buy-btn").is_enabled():
        assert select_available_variant(driver), "No purchasable product variant was found"
    buy_now(driver)
    return product_name


def checkout_as_guest(driver):
    # Hàm kiểm tra khách vãng lai mở giỏ hàng, vào thanh toán và bị chuyển hướng về /login khi bấm đặt hàng
    click(driver, ".navbar-brand-box")
    wait_for_path(driver, "/")
    open_cart(driver)
    go_to_checkout(driver)
    click_button(driver, "Xác nhận đặt hàng")
    wait_for_path(driver, "/login")


def register(driver):
    # Hàm đăng ký tài khoản khách hàng mới (hoặc chuyển về /login nếu tài khoản đã tồn tại)
    driver.get(f"{BASE_URL}/register")
    wait_for_path(driver, "/register")
    fill(driver, 'input[name="fullName"]', CUSTOMER_NAME)
    fill(driver, 'input[name="username"]', CUSTOMER_USERNAME)
    fill(driver, 'input[name="email"]', CUSTOMER_EMAIL)
    fill(driver, 'input[name="phone"]', CUSTOMER_PHONE)
    fill(driver, 'textarea[name="address"]', CUSTOMER_ADDRESS)
    fill(driver, 'input[name="password"]', CUSTOMER_PASSWORD)
    fill(driver, 'input[name="confirmPassword"]', CUSTOMER_PASSWORD)
    click_button(driver, "Đăng ký")
    alert = wait_for(driver, EC.alert_is_present())
    message = alert.text
    alert.accept()

    if "Đăng ký thành công" in message:
        wait_for_path(driver, "/login")
    elif "đã tồn tại" in message.lower():
        driver.get(f"{BASE_URL}/login")
        wait_for_path(driver, "/login")
    else:
        raise AssertionError(f"Unexpected registration result: {message}")


def place_first_order(driver, product_name):
    # Hàm đặt đơn hàng đầu tiên với ghi chú "case #1", kiểm tra hóa đơn, giả lập in hóa đơn và trả về mã đơn
    open_cart(driver)
    wait_for(
        driver,
        lambda _: cart_item_quantity(driver, product_name) == "1",
        message=f"{product_name} was not loaded in the cart",
    )
    go_to_checkout(driver)
    fill(driver, 'textarea[name="note"]', "case #1")
    click_button(driver, "Xác nhận đặt hàng")
    wait_for_path(driver, "/orders")

    order = wait_for(
        driver,
        lambda current_driver: card_with_text(current_driver, HISTORY_CARD, "case #1"),
    )
    assert product_name in order.text
    order_id = order_id_from_history_card(order)

    click_button(driver, "Xem hóa đơn", order)
    wait_for(
        driver,
        lambda current_driver: f"#{order_id}"
        in current_driver.find_element(By.CSS_SELECTOR, ".invoice-print-area").text,
        message=f"Invoice does not show #{order_id}",
    )
    # Selenium không bấm được hộp thoại Print của trình duyệt nên thay window.print.
    driver.execute_script(
        "window.__seleniumPrintCalled = false; "
        "window.print = () => { window.__seleniumPrintCalled = true; };"
    )
    click_button(driver, "In hóa đơn")
    wait_for(
        driver,
        lambda current_driver: current_driver.execute_script(
            "return window.__seleniumPrintCalled"
        ),
        message="window.print was not called",
    )
    click_button(driver, "Đóng")
    wait_for(
        driver,
        EC.invisibility_of_element_located(
            (By.CSS_SELECTOR, ".invoice-modal-overlay")
        ),
    )
    click_link(driver, "Tiếp tục mua hàng")
    wait_for_path(driver, "/products")
    return order_id


def staff_deliver_order(driver, order_id):
    # Hàm cho nhân viên xử lý đơn hàng qua các trạng thái: Đã xác nhận -> Đang giao hàng -> Đã giao hàng
    click(driver, 'a[href="/admin/orders"]')
    wait_for_path(driver, "/admin/orders")
    selector = f'[data-order-id="{order_id}"]'
    assert f"#{order_id}" in find(driver, selector).text

    for label, status in (
        ("Xác nhận đơn", "Đã xác nhận"),
        ("Giao hàng", "Đang giao hàng"),
        ("Đã giao hàng", "Đã giao hàng"),
    ):
        click_button(driver, label, find(driver, selector))

        def status_updated(current_driver):
            order = current_driver.find_element(By.CSS_SELECTOR, selector)
            return status in order.text

        wait_for(driver, status_updated, message=f"Status not updated: {status}")


def receive_and_review(driver, order_id):
    # Hàm cho khách hàng xác nhận đã nhận hàng (Hoàn thành) và gửi đánh giá 4 sao kèm bình luận
    click(driver, 'a[href="/orders"]')
    wait_for_path(driver, "/orders")
    label = f"#{order_id}"
    order = wait_for(
        driver,
        lambda current_driver: card_with_text(current_driver, HISTORY_CARD, label),
    )
    click_button(driver, "Tôi đã nhận hàng", order)
    accept_alert(driver, "Bạn xác nhận đã nhận đủ hàng?")
    wait_for(
        driver,
        lambda current_driver: "Hoàn thành"
        in card_with_text(current_driver, HISTORY_CARD, label).text,
    )
    click_button(driver, "Đánh giá", card_with_text(driver, HISTORY_CARD, label))
    Select(find(driver, '[name="rating"]')).select_by_value("4")
    fill(driver, 'textarea[name="comment"]', "khá tốt")
    click_button(driver, "Gửi đánh giá")
    wait_for_toast(driver, "Đánh giá sản phẩm thành công")


def update_profile(driver):
    # Hàm cập nhật thông tin tài khoản trên trang /profile và xác nhận thông báo lưu thành công
    click(driver, 'a[href="/profile"]')
    wait_for_path(driver, "/profile")
    wait_for(
        driver,
        EC.visibility_of_element_located((By.NAME, "fullName")),
    )
    fill(driver, 'input[name="fullName"]', CUSTOMER_NAME)
    fill(driver, 'input[name="password"]', CUSTOMER_PASSWORD)
    fill(driver, 'input[name="confirmPassword"]', CUSTOMER_PASSWORD)
    click_button(driver, "Lưu thay đổi")
    wait_for_toast(driver, "Cập nhật thông tin tài khoản thành công")


def check_iphone_out_of_stock(driver):
    # Hàm kiểm tra trạng thái "Hết hàng" và nút mua bị vô hiệu hóa trên iPhone 15 Pro Max bản 512GB
    click(driver, ".navbar-brand-box")
    wait_for_path(driver, "/")
    click_in_card(driver, "iPhone 15 Pro Max", ".product-name")
    wait_for_product_page(driver, "iPhone 15 Pro Max")
    assert version_button(driver, "256GB").get_attribute("aria-pressed") == "true"
    assert find(driver, ".detail-buy-btn").is_enabled()

    choose_version(driver, "512GB")
    sold_out_color_name = next(
        (
            color.get_attribute("aria-label")
            for color in color_buttons(driver)
            if "Hết hàng" in color.text
        ),
        None,
    )
    assert sold_out_color_name, "No sold-out color found for the 512GB version"
    color_selector = (
        f'.detail-options button.option-btn[aria-label="{sold_out_color_name}"]'
    )
    click(driver, color_selector)
    wait_for(
        driver,
        lambda current_driver: any(
            color.get_attribute("aria-label") == sold_out_color_name
            and color.get_attribute("aria-pressed") == "true"
            for color in color_buttons(current_driver)
        ),
        message=f"Sold-out color was not selected: {sold_out_color_name}",
    )
    sold_out_color = next(
        color
        for color in color_buttons(driver)
        if color.get_attribute("aria-label") == sold_out_color_name
    )
    assert "Hết hàng" in sold_out_color.text
    buy_button = find(driver, ".detail-buy-btn")
    assert not buy_button.is_enabled()
    assert buy_button.text.strip() == "Hết hàng"

    click(driver, ".breadcrumb a[href='/products']")
    wait_for_path(driver, "/products")


def compare_xiaomi(driver):
    # Hàm lọc hãng Xiaomi, chọn Xiaomi 14 Ultra và Xiaomi 14 Pro để so sánh RAM (16GB, 12GB) rồi đóng modal
    click_button(driver, "Xiaomi")
    products = ["Xiaomi 14 Ultra", "Xiaomi 14 Pro"]
    wait_for(
        driver,
        lambda current_driver: [
            name.text.strip()
            for name in current_driver.find_elements(
                By.CSS_SELECTOR, ".product-card .product-name"
            )[:2]
        ]
        == products,
        message=f"First two products are not: {products}",
    )
    for product_name in products:
        click_in_card(driver, product_name, "button.compare-btn")

    click_button(driver, "So sánh 2 sản phẩm")
    def get_ram_values(current_driver):
        section = current_driver.find_element(By.ID, "quickCompare")
        for row in section.find_elements(By.CSS_SELECTOR, ".compare-row"):
            labels = row.find_elements(By.CSS_SELECTOR, ".compare-label")
            if labels and labels[0].text.strip() == "RAM":
                cells = row.find_elements(By.CSS_SELECTOR, ".compare-cell")
                values = [cell.text.strip() for cell in cells[1:]]
                if len(values) == 2 and all(values):
                    return values
        return False

    ram_values = wait_for(
        driver,
        get_ram_values,
        message="RAM values did not appear in the comparison",
    )
    for ram in ("16GB", "12GB"):
        assert any(
            re.search(rf"\b{ram}\b", value) for value in ram_values
        ), f"{ram} not in: {ram_values}"

    driver.execute_script("document.querySelector('.compare-modal-overlay').click()")
    wait_for(
        driver,
        EC.invisibility_of_element_located(
            (By.CSS_SELECTOR, ".compare-modal-overlay")
        ),
    )


def order_from_wishlist(driver):
    # Hàm thêm sản phẩm Xiaomi vào wishlist, chọn mẫu tồn kho >= 2, tăng số lượng lên 2, áp mã SALE10 và đặt đơn
    product_names = wait_for(
        driver,
        lambda current_driver: [
            name.text.strip()
            for name in current_driver.find_elements(
                By.CSS_SELECTOR, ".product-card .product-name"
            )
        ]
        or False,
        message="No Xiaomi products are listed",
    )

    for index, candidate_name in enumerate(product_names):
        click_in_card(driver, candidate_name, ".product-name")
        wait_for_product_page(driver, candidate_name)
        if has_button(driver, "Yêu thích"):
            click_button(driver, "Yêu thích")
            wait_for(
                driver,
                lambda current_driver: has_button(
                    current_driver, "Đã yêu thích"
                ),
                message=f"Could not add {candidate_name} to wishlist",
            )

        if index < len(product_names) - 1:
            driver.get(f"{BASE_URL}/products")
            wait_for_path(driver, "/products")
            click_button(driver, "Xiaomi")
            wait_for(
                driver,
                lambda current_driver: catalog_card_for(
                    current_driver, product_names[index + 1]
                ),
                message=f"Product not listed: {product_names[index + 1]}",
            )

    click(driver, 'a[href="/wishlist"]')
    wait_for_path(driver, "/wishlist")
    ordered_product_name = None
    for index, candidate_name in enumerate(product_names):
        wishlist_card = wait_for(
            driver,
            lambda current_driver: card_with_text(
                current_driver, ".wishlist-card", candidate_name
            ),
            message=f"Product not found in wishlist: {candidate_name}",
        )
        click_button(driver, "Thêm vào giỏ", wishlist_card)
        wait_for_product_page(driver, candidate_name)

        if index == 0:
            available = False
            if any("512GB" in button.text for button in version_buttons(driver)):
                choose_version(driver, "512GB")
                white_color = next(
                    (
                        color
                        for color in color_buttons(driver)
                        if re.search(
                            "trắng|white",
                            color.get_attribute("aria-label"),
                            re.I,
                        )
                    ),
                    None,
                )
                if white_color is not None:
                    click_element(driver, white_color)
                    available = find(driver, ".detail-buy-btn").is_enabled()
        else:
            available = select_available_variant(driver)

        if not available:
            driver.back()
            wait_for_path(driver, "/wishlist")
            continue

        buy_now(driver)
        open_cart(driver)
        cart_card = wait_for(
            driver,
            lambda current_driver: card_with_text(
                current_driver, "main .card", candidate_name
            ),
        )
        wait_for(
            driver,
            lambda _: cart_item_quantity(driver, candidate_name) == "1",
        )
        stock_match = re.search(r"Tồn kho:\s*(\d+)", cart_card.text)
        assert stock_match, f"Could not read stock for {candidate_name}"
        if int(stock_match.group(1)) < 2:
            click_button(driver, "Xóa", cart_card)
            accept_alert(driver, "Bạn có chắc muốn xóa sản phẩm này không?")
            wait_for(
                driver,
                lambda current_driver: not any(
                    candidate_name in card.text
                    for card in current_driver.find_elements(
                        By.CSS_SELECTOR, "main .card"
                    )
                ),
                message=f"Could not remove low-stock item: {candidate_name}",
            )
            driver.get(f"{BASE_URL}/wishlist")
            wait_for_path(driver, "/wishlist")
            continue

        click_button(driver, "+", cart_card)
        wait_for(
            driver,
            lambda _: cart_item_quantity(driver, candidate_name) == "2",
        )
        ordered_product_name = candidate_name
        break

    assert ordered_product_name, "No Xiaomi product has enough stock for quantity 2"

    go_to_checkout(driver)
    fill(driver, 'input[placeholder*="SALE"]', "SALE10")
    click_button(driver, "Áp dụng")
    wait_for_toast(driver, "Áp dụng mã SALE10 thành công")
    Select(find(driver, 'select[name="paymentMethod"]')).select_by_value("BANK")
    fill(driver, 'textarea[name="address"]', CUSTOMER_ADDRESS)
    click_button(driver, "Xác nhận đặt hàng")
    wait_for_toast(driver, "Đặt hàng thành công")
    wait_for_path(driver, "/orders")

    order = wait_for(
        driver,
        lambda current_driver: card_with_text(
            current_driver, HISTORY_CARD, ordered_product_name
        ),
    )
    for text in ("BANK", "SALE10", CUSTOMER_ADDRESS):
        assert text in order.text
    row = next(
        row
        for row in order.find_elements(By.CSS_SELECTOR, "tbody tr")
        if ordered_product_name in row.text
    )
    assert row.find_elements(By.TAG_NAME, "td")[3].text.strip() == "2"
    return order_id_from_history_card(order)


def cancel_order(driver, order_id):
    # Hàm hủy đơn hàng theo order_id với lý do "nhầm số lượng" và kiểm tra trạng thái "Đã hủy"
    label = f"#{order_id}"
    click_button(
        driver, "Hủy đơn hàng", card_with_text(driver, HISTORY_CARD, label)
    )
    fill(
        driver,
        'textarea[placeholder="Nhập lý do hủy đơn hàng..."]',
        "nhầm số lượng",
    )
    click_button(driver, "Xác nhận hủy đơn")
    wait_for_toast(driver, "Đã hủy đơn")

    def cancelled(current_driver):
        text = card_with_text(current_driver, HISTORY_CARD, label).text
        return "Đã hủy" in text and "nhầm số lượng" in text

    wait_for(driver, cancelled, message=f"Order {label} was not cancelled")


@pytest.fixture
def driver():
    # Fixture khởi tạo trình duyệt Chrome với cấu hình kích thước và tắt cảnh báo mật khẩu, rồi đóng sau test
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1440,1000")
    # Tắt popup "mật khẩu bị lộ" của Chrome khi đăng nhập bằng 123123.
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


def test_customer_purchase_staff_delivery_and_second_order_cancel(driver):
    # Hàm test E2E tích hợp toàn bộ luồng mua hàng, giao nhận, đánh giá, so sánh, đặt từ wishlist và hủy đơn
    product_name = add_samsung_to_cart(driver)
    checkout_as_guest(driver)
    register(driver)
    login(driver, CUSTOMER_USERNAME, CUSTOMER_PASSWORD, "/")
    first_order_id = place_first_order(driver, product_name)

    logout(driver)
    login(driver, STAFF_USERNAME, STAFF_PASSWORD, "/admin")
    staff_deliver_order(driver, first_order_id)

    logout(driver)
    login(driver, CUSTOMER_USERNAME, CUSTOMER_PASSWORD, "/")
    receive_and_review(driver, first_order_id)
    update_profile(driver)

    check_iphone_out_of_stock(driver)
    compare_xiaomi(driver)
    second_order_id = order_from_wishlist(driver)
    cancel_order(driver, second_order_id)
