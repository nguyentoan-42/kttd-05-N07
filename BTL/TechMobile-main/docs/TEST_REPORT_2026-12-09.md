# Báo cáo kiểm thử TechMobile

**Ngày đánh giá:** 09/12/2026  
**Phạm vi:** Đối chiếu bằng chứng hiện có với yêu cầu: cài đặt và kiểm thử các chức năng Must; kiến trúc phân tầng hoặc MVC; unit test cho nghiệp vụ; ít nhất một chức năng thực hiện theo TDD.

## Kết luận

**Chưa đủ bằng chứng để xác nhận toàn bộ yêu cầu đã hoàn thành.** Source có cấu trúc phân tầng và có các bộ kiểm thử nghiệp vụ/API cùng một hành trình Selenium. Tuy nhiên, trong lần đánh giá này không thể chạy bộ kiểm thử Node hoặc trình duyệt; file Selenium ở thư mục gốc không được pytest thu thập mặc định; chưa tìm thấy bằng chứng cho quy trình TDD; và chưa có danh sách chức năng Must để lập ma trận bao phủ.

Đây là đánh giá dựa trên source, cấu hình và báo cáo kiểm thử đã lưu. Không xem các kết quả được ghi trong báo cáo cũ là kết quả chạy lại ngày 09/12.

## Đối chiếu yêu cầu

| Yêu cầu | Bằng chứng | Đánh giá |
|---|---|---|
| Cài đặt và kiểm thử web; chức năng Must hoạt động | `package.json` có scripts `test`, `test:ui`, `build`. Hành trình Selenium bao phủ một số thao tác mua hàng và quản lý đơn. Báo cáo 06/11 ghi nhận 39/39 domain/HTTP, Chrome smoke và 32/32 UI đạt. Không có danh sách Must để đối chiếu; các lệnh Node/build và browser không chạy được trong phiên đánh giá này. | **Chưa xác nhận đầy đủ** |
| Mã theo kiến trúc phân tầng hoặc MVC | Backend tách điểm vào/API ở `server/index.cjs`, nghiệp vụ ở `server/domain.cjs` và `server/commerce.cjs`, lưu trữ/giao dịch ở `server/store.cjs`; frontend gọi API qua service. | **Có bằng chứng phù hợp kiến trúc phân tầng** |
| Unit test cho xử lý nghiệp vụ | Có các file test riêng cho inventory/domain, commerce, receipt import và chuẩn hóa ID trong `tests/`. Qua thống kê khai báo `test(...)` trong các file `.test.cjs`, hiện có **45 test case**. Không chạy được `npm.cmd test` trong môi trường này vì không tìm thấy Node/npm. | **Có test; kết quả chạy hiện tại chưa xác minh** |
| Ít nhất một chức năng theo TDD | Không tìm thấy tài liệu hoặc bằng chứng ghi nhận chu trình Red → Green → Refactor cho một chức năng cụ thể. Một test hiện diện cùng phần triển khai không chứng minh thứ tự phát triển. | **Chưa có bằng chứng** |

## Phạm vi của hành trình Selenium

File [test_customer_order_journey.py](../test_customer_order_journey.py) có một hàm test tổng hợp, sử dụng Chrome/Selenium. Hành trình kiểm tra một số chức năng: tìm và chọn sản phẩm, thêm giỏ, đăng ký/đăng nhập, đặt hàng, xử lý giao hàng bằng tài khoản nhân viên, xác nhận nhận hàng, đánh giá, cập nhật hồ sơ, so sánh, wishlist và hủy đơn.

Đây là **kiểm thử đầu-cuối (E2E)**, không phải unit test nghiệp vụ. Một luồng lớn cũng khiến lỗi ở bước đầu có thể ngăn các bước sau được thực thi. Nó chưa chứng minh toàn bộ chức năng Must hoặc các trường hợp lỗi, quyền truy cập, dữ liệu biên và tính độc lập giữa test.

### Phát hiện về thu thập test

- [pytest.ini](../pytest.ini) đặt `testpaths = tests`, do đó file ở thư mục gốc không được thu thập trong lần chạy pytest mặc định.
- Lệnh `python -m pytest --collect-only -q` thu thập **1 test** tại [tests/e2e/test_customer_order_journey.py](../tests/e2e/test_customer_order_journey.py), không phải file gốc được yêu cầu đánh giá.
- Bản tại `tests/e2e` có opt-in `TECHMOBILE_E2E_ALLOW_WRITES=1` và chỉ cho URL localhost. Bản gốc khác với bản này, hard-code URL và thông tin đăng nhập, không có cùng hàng rào cho phép ghi.
- Hành trình E2E tạo/cập nhật tài khoản, đơn hàng, hồ sơ và dữ liệu liên quan. Theo [hướng dẫn Selenium](SELENIUM_E2E.md), chỉ chạy trên bản dữ liệu dùng riêng; không chạy trên `db.json` quan trọng.

## Kết quả kiểm tra trong lần đánh giá này

| Kiểm tra | Kết quả | Ghi chú |
|---|---|---|
| Kiểm tra cú pháp Python/Pylance | Đạt | Không có lỗi cú pháp hoặc diagnostic trên file được kiểm tra. |
| `python -m pytest --collect-only -q` | Đạt | Thu thập một E2E test trong `tests/e2e`; không thu thập file gốc ở thư mục dự án. Đây chỉ là kiểm tra thu thập, **không chạy chức năng web**. |
| `npm.cmd test` | Không chạy | Môi trường không nhận diện `npm.cmd`; không tìm thấy Node/npm ở các vị trí cài đặt đã kiểm tra. |
| Selenium E2E chạy trên trình duyệt | Chưa chạy | Test có quyền ghi dữ liệu; không bật ghi và không dùng bản sao dữ liệu/API để thực hiện trong lần đánh giá này. |
| Build/lint | Chưa chạy | Cần môi trường Node/npm. |

### Kết quả cũ có trong tài liệu dự án

[Báo cáo import và giá ngày 06/11/2026](IMPORT_AND_PRICES_2026-11-06.md) ghi nhận 39/39 domain/HTTP, Chrome smoke, full UI 32/32 và build đạt. Đây là kết quả đã lưu từ lần kiểm thử trước, **không phải kết quả chạy lại trong báo cáo hiện tại**.

## Kiến trúc và unit test

Backend hiện có sự phân tách trách nhiệm quan sát được:

- `server/index.cjs`: cấu hình API, xác thực phiên và nối các module.
- `server/domain.cjs` / `server/commerce.cjs`: xử lý quy tắc và lệnh nghiệp vụ.
- `server/store.cjs`: quản lý trạng thái, giao dịch và ghi snapshot.
- `tests/*.test.cjs`: kiểm tra nghiệp vụ, tính tồn kho, phiếu nhập, mã ID và một số hành vi HTTP.

Cấu trúc này hỗ trợ yêu cầu **phân tầng**; không cần gọi đây là MVC. Việc có test case trong source cho thấy đã xây dựng bộ test nghiệp vụ, nhưng chưa thể kết luận chúng pass ở thời điểm báo cáo vì không chạy được Node test runner.

## Hạn chế và việc cần bổ sung

1. Tạo ma trận **Must → test case → kết quả** từ danh sách Must chính thức; hiện tài liệu được xem xét chưa cung cấp danh sách có thể dùng để xác nhận độ bao phủ.
2. Chọn một quy tắc nghiệp vụ cụ thể làm TDD; lưu bằng chứng test thất bại trước khi triển khai, test đạt sau khi triển khai và bước refactor.
3. Dùng một bản sao dữ liệu/API dành riêng cho E2E; hợp nhất hoặc loại bỏ bản test gốc để tránh nhầm file không được pytest thu thập với test chính thức.
4. Trong môi trường có Node/npm, chạy và lưu kết quả `npm.cmd test`, `npm.cmd run build`, `npm.cmd run lint`; chỉ bật E2E ghi dữ liệu theo hướng dẫn trong `docs/SELENIUM_E2E.md` và trên dữ liệu dùng riêng.

## Hướng dẫn chạy lại

Kiểm thử nghiệp vụ và build:

```powershell
npm.cmd test
npm.cmd run build
```

E2E ghi dữ liệu — chỉ chạy với API và dữ liệu dùng riêng, sau khi đọc [SELENIUM_E2E.md](SELENIUM_E2E.md):

```powershell
$env:TECHMOBILE_E2E_ALLOW_WRITES = '1'
$env:TECHMOBILE_BASE_URL = 'http://localhost:5173'
$env:TECHMOBILE_STAFF_PASSWORD = '<mật khẩu staff của môi trường test>'
python -m pytest -m e2e
```

**Không chạy lệnh E2E trên dữ liệu dự án đang dùng.**
