# TechMobile - Website bán điện thoại

TechMobile là website bán điện thoại được xây dựng bằng **ReactJS + Vite** ở phía client và sử dụng **json-server** làm API giả lập phục vụ học tập, demo và bảo vệ đồ án môn Công nghệ Web.

## 1. Công nghệ sử dụng

- **ReactJS**: xây dựng giao diện người dùng theo component.
- **Vite**: công cụ khởi tạo và chạy project React nhanh.
- **React Router DOM**: điều hướng giữa các trang.
- **Axios**: gọi API từ `json-server`.
- **Bootstrap**: hỗ trợ giao diện responsive.
- **React Icons**: sử dụng icon trong giao diện.
- **Recharts**: hiển thị biểu đồ thống kê trong trang quản trị.
- **json-server**: tạo API giả lập từ file `db.json`.
- **localStorage**: lưu giỏ hàng, so sánh sản phẩm, yêu thích và thông tin đăng nhập phía client.

## 2. Chức năng chính

### 2.1. Phía khách hàng

- Xem trang chủ.
- Xem danh sách sản phẩm.
- Tìm kiếm sản phẩm.
- Lọc sản phẩm theo hãng, khoảng giá.
- Sắp xếp sản phẩm.
- Xem chi tiết sản phẩm.
- Chọn màu sắc và dung lượng sản phẩm.
- Thêm sản phẩm vào giỏ hàng.
- Cập nhật số lượng sản phẩm trong giỏ hàng.
- Thanh toán và tạo đơn hàng.
- Áp dụng mã giảm giá.
- Thanh toán khi nhận hàng hoặc chuyển khoản ngân hàng bằng mã QR.
- Theo dõi lịch sử đơn hàng.
- Hủy đơn hàng khi đơn còn ở trạng thái chờ xác nhận.
- Nhập lý do hủy đơn hàng.
- Xem hóa đơn.
- Xác nhận đã nhận hàng.
- Đánh giá sản phẩm sau khi đơn hàng hoàn thành.
- Thêm sản phẩm vào danh sách yêu thích.
- Xem danh sách sản phẩm yêu thích.
- Thêm sản phẩm yêu thích vào giỏ hàng.
- Thêm sản phẩm vào danh sách so sánh.
- So sánh thông tin các sản phẩm.

### 2.2. Phía quản trị

- Xem dashboard tổng quan.
- Thống kê sản phẩm, tài khoản, đơn hàng và doanh thu.
- Xem biểu đồ doanh thu theo tháng.
- Xem biểu đồ trạng thái đơn hàng.
- Xuất báo cáo doanh thu dạng CSV có thể mở bằng Excel.
- Quản lý sản phẩm.
- Thêm, sửa sản phẩm.
- Ngừng bán hoặc bán lại sản phẩm thay vì xóa trực tiếp.
- Quản lý danh mục sản phẩm.
- Quản lý người dùng.
- Quản lý nhân viên.
- Quản lý đơn hàng.
- Cập nhật trạng thái đơn hàng:
  - Chờ xác nhận
  - Đã xác nhận
  - Đang giao hàng
  - Đã giao hàng
  - Hoàn thành
  - Đã hủy
- Hủy đơn hàng kèm lý do.
- Hoàn lại tồn kho khi hủy đơn.
- Cập nhật trạng thái thanh toán cho đơn chuyển khoản.
- Quản lý mã giảm giá.

## 3. Cấu trúc thư mục chính

```txt
phone-store/
├── public/
│   └── IMG/
├── src/
│   ├── assets/
│   │   └── css/
│   │       ├── style.css
│   │       └── product-detail.css
│   ├── components/
│   │   ├── AdminLayout.jsx
│   │   ├── AdminSidebar.jsx
│   │   ├── Footer.jsx
│   │   ├── Header.jsx
│   │   ├── FloatingPanels.jsx
│   │   ├── OrderInvoiceModal.jsx
│   │   ├── ProductCard.jsx
│   │   ├── ProductReviews.jsx
│   │   ├── ProtectedRoute.jsx
│   │   ├── RatingStars.jsx
│   │   └── ScrollToTop.jsx
│   ├── pages/
│   │   ├── admin/
│   │   │   ├── CategoryManager.jsx
│   │   │   ├── CouponManager.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   ├── OrderManager.jsx
│   │   │   ├── ProductManager.jsx
│   │   │   ├── StaffManager.jsx
│   │   │   └── UserManager.jsx
│   │   └── client/
│   │       ├── Cart.jsx
│   │       ├── Checkout.jsx
│   │       ├── Home.jsx
│   │       ├── Login.jsx
│   │       ├── OrderHistory.jsx
│   │       ├── ProductDetail.jsx
│   │       ├── ProductList.jsx
│   │       ├── Profile.jsx
│   │       ├── Register.jsx
│   │       └── Wishlist.jsx
│   ├── services/
│   │   └── api.js
│   ├── utils/
│   │   ├── auth.js
│   │   ├── formatPrice.js
│   │   └── shopActions.js
│   ├── App.jsx
│   └── main.jsx
├── db.json
├── package.json
└── README.md
```

## 4. Cài đặt project

### Bước 1: Clone project từ GitHub

```bash
git clone <link-repository>
cd phone-store
```

### Bước 2: Cài đặt thư viện

```bash
npm install
```

### Bước 3: Cài đặt json-server nếu máy chưa có

```bash
npm install -g json-server
```

## 5. Chạy project

Project cần chạy song song **frontend** và **API giả lập**.

### Terminal 1: Chạy API

```bash
npm.cmd run server
```

API sẽ chạy tại:

```txt
http://127.0.0.1:3000
```

### Terminal 2: Chạy frontend React + Vite

```bash
npm.cmd run dev
npm.cmd run server
```

Frontend sẽ chạy tại:

```txt
http://localhost:5173
```

## 6. Cấu hình API

File cấu hình API nằm tại:

```txt
src/services/api.js
```

Ví dụ cấu hình local:

```js
import axios from 'axios'

const api = axios.create({
  baseURL: 'http://127.0.0.1:3000'
})

export default api
```

Nếu deploy frontend online, nên đổi sang biến môi trường:

```js
import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://127.0.0.1:3000'
})

export default api
```

Khi chạy local, tạo file `.env`:

```env
VITE_API_URL=http://127.0.0.1:3000
```

## 7. Tài khoản đăng nhập

Tài khoản mẫu được lưu trong file:

```txt
db.json
```

Người dùng có thể kiểm tra trong collection:

```txt
/users
```

Các vai trò chính:

- `customer`: khách hàng.
- `staff`: nhân viên.
- `admin`: quản trị viên.

## 8. Luồng trạng thái đơn hàng

```txt
pending -> confirmed -> shipping -> delivered -> completed
```

Ý nghĩa:

- `pending`: chờ xác nhận.
- `confirmed`: đã xác nhận.
- `shipping`: đang giao hàng.
- `delivered`: đã giao hàng, chờ khách xác nhận.
- `completed`: hoàn thành sau khi khách xác nhận đã nhận hàng.
- `cancelled`: đơn hàng đã bị hủy.

## 9. Luồng thanh toán

### COD - Thanh toán khi nhận hàng

```txt
Đặt hàng -> Chưa thanh toán -> Khách xác nhận đã nhận hàng -> Đã thanh toán
```

Với đơn COD, hệ thống tự chuyển `paymentStatus` sang `paid` khi khách hàng bấm **Tôi đã nhận hàng**.

### BANK - Chuyển khoản ngân hàng

```txt
Đặt hàng -> Chưa thanh toán -> Admin kiểm tra chuyển khoản -> Đã thanh toán
```

Với đơn chuyển khoản, hệ thống hiển thị mã QR ngân hàng ở trang checkout. Sau khi khách chuyển khoản, admin kiểm tra và cập nhật trạng thái thanh toán.

## 10. Deploy

Có thể deploy frontend bằng GitHub kết hợp với Vercel, Netlify hoặc GitHub Pages.

Lưu ý:

- React + Vite có thể deploy online dưới dạng web tĩnh.
- `json-server` chạy local nên không tự hoạt động trên môi trường hosting tĩnh.
- Nếu muốn các chức năng động như đặt hàng, quản lý đơn hàng, đăng nhập hoạt động online đầy đủ thì cần deploy API riêng hoặc xây dựng backend thật.

Thiết lập deploy frontend trên Vercel:

```txt
Framework Preset: Vite
Build Command: npm run build
Output Directory: dist
Install Command: npm install
```

## 11. Các lệnh Git cơ bản

Kiểm tra trạng thái:

```bash
git status
```

Thêm file vào Git:

```bash
git add .
```

Commit:

```bash
git commit -m "Hoan thien project TechMobile"
```

Đổi branch chính sang main:

```bash
git branch -M main
```

Thêm remote GitHub:

```bash
git remote add origin <link-repository>
```

Push code:

```bash
git push -u origin main
```

## 12. Hướng phát triển

Một số hướng có thể cải tiến trong tương lai:

- Xây dựng backend thật bằng NodeJS + Express.
- Sử dụng database thật như MySQL hoặc MongoDB.
- Bảo mật đăng nhập bằng JWT.
- Mã hóa mật khẩu người dùng.
- Tích hợp thanh toán online thật qua VNPay, MoMo hoặc ZaloPay.
- Gửi email xác nhận đơn hàng.
- Upload ảnh sản phẩm trực tiếp lên server/cloud.
- Quản lý tồn kho theo từng biến thể màu sắc và dung lượng.
- Quản lý banner trong admin.
- Phân quyền nhân viên chi tiết hơn.
- Phân trang danh sách sản phẩm.
- Tìm kiếm nâng cao theo RAM, ROM, camera, pin và các thông số kỹ thuật khác.

## 13. Ghi chú

Dự án được xây dựng nhằm mục đích học tập và mô phỏng quy trình hoạt động của một website thương mại điện tử bán điện thoại. Phiên bản hiện tại sử dụng `json-server` để giả lập API, phù hợp cho demo, kiểm thử chức năng và bảo vệ đồ án.
