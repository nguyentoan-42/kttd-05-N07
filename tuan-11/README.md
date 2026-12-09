Cài thư viện hỗ trợ xuất báo cáo html
```bash
pip install pytest-html pytest-repeat
```

Chạy 6 test case lặp lại 3 lần liên tiếp (tổng 18 lượt chạy) rồi xuất ra file
```bash
pytest test_pom.py --count=3 --html=report.html --self-contained-html
```
(--self-contained-html giúp gói gọn toàn bộ giao diện CSS vào thẳng 1 file report.html duy nhất)
