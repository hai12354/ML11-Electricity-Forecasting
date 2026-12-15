# Kiểm thử giao diện ML11 Energy Forecasting

Ảnh PNG do Chromium chụp trực tiếp từ máy chủ Streamlit trên 127.0.0.1 bằng [Playwright](../../scripts/browser_qa.py). Mỗi ảnh ghi đúng khung nhìn lúc mở trang, không ghép màn hình. Cuộn trong ứng dụng để xem các bảng phía dưới.

|Trang|Máy tính 1440 × 900|Điện thoại 390 × 844|
|---|---|---|
|Tổng quan|[Xem](01_1440x900.png)|[Xem](01_390x844.png)|
|Phân tích dữ liệu|[Xem](02_1440x900.png)|[Xem](02_390x844.png)|
|Cụm khách hàng|[Xem](03_1440x900.png)|[Xem](03_390x844.png)|
|So sánh mô hình|[Xem](04_1440x900.png)|[Xem](04_390x844.png)|
|Dự báo 24 giờ|[Xem](05_1440x900.png)|[Xem](05_390x844.png)|
|Đánh giá|[Xem](06_1440x900.png)|[Xem](06_390x844.png)|
|Giới thiệu và tiến độ|[Xem](07_1440x900.png)|[Xem](07_390x844.png)|

Trong cùng thư mục có các kích thước 1920 × 1080, 1366 × 768 và 768 × 1024. Xem thêm [thanh điều hướng](sidebar_390.png), [thẻ Giáng sinh](christmas.png) và [CSV tải thật](forecast.csv).

[qa.json](qa.json) ghi mức tràn ngang vùng chính theo điểm ảnh, phần tử tiêu đề và thẻ bị cắt, cảnh báo, lỗi JavaScript và thời gian từng thao tác. Thời gian gồm chờ nạp, chuyển menu và khoảng chờ cố định để biểu đồ ổn định. Đây không phải phép đo độ trễ suy luận. Bảng nhiều cột có cuộn bên trong khung riêng. Bộ kiểm tra không phát hiện được mọi vấn đề thị giác trong biểu đồ canvas.

Chạy từ thư mục gốc bằng Python có Playwright và Chromium đã cài. Trên máy kiểm thử dùng môi trường hai_ai để điều khiển trình duyệt, máy chủ vẫn chạy Python của ml11. Có thể đặt ML11_PYTHON thành đường dẫn Python chạy Streamlit. Không thay đổi mô hình hoặc kết quả kiểm tra khi chụp.
