# Thẻ mô hình · Hist31

Mục đích là dự báo lịch sử theo ngày cho khách hàng có dữ liệu gần nhất. Mỗi lần phát hành 00h tạo đồng thời 24 hàng đặc trưng cho từng điểm. Không dùng dự báo như lệnh điều độ hoặc căn cứ duy nhất để mua điện.

## Dữ liệu và tham số

|Khoảng kể cả hai biên|Vai trò|
|---|---|
|01/01/2011–31/03/2014|Lịch sử hồ sơ, phân cụm 369 điểm, mã −1 cho MT_178|
|01/04–30/06/2014|Huấn luyện có giám sát. Ridge và cây lấy mỗi ba ngày từ 01/04, 31 ngày × 370 × 24 = 275.280 dòng. MLP dùng 91 ngày|
|01/07–31/08/2014|Chọn MAE gộp thấp nhất, dừng mạng bằng MSE chuẩn hóa|
|01/09–31/10/2014|Hiệu chỉnh bán kính hạng 50/61, theo mô hình, điểm và bước|
|01/11–31/12/2014|Đánh giá ngày kế tiếp với lịch sử đo thực trước mỗi 00h, không huấn luyện lại|

43 biến gồm bốn trễ cùng giờ (1, 2, 7, 14 ngày), 13 biến lịch và chu kỳ, 15 thống kê cửa sổ, sáu biến hồ sơ và năm chỉ báo cụm. Tải chia cho trung bình 14 ngày có sàn 1 kW. Khôi phục kW và chặn âm. Cây HistGradientBoostingRegressor dùng tối đa 31 lá, 60 vòng, tốc độ 0,1, hạt giống 110, không dừng dựa trên chia ngẫu nhiên. Mô hình chung học quan hệ giữa tải và giờ. Không huấn luyện 24 cây độc lập.

## Kết quả và rủi ro

[Khóa mô hình](results/experiments/lock.json) · [Xác thực](results/metrics/validation.csv) · [Kiểm tra](results/metrics/test.csv) · [Nhóm](results/metrics/groups.csv).

- MAE 46,1397 kW, RMSE 362,0742 kW, MASE 0,9097, WAPE 8,5745%, R² 0,9789. Dự báo thừa trung bình 13,19 kW. WAPE vĩ mô 10,58%. Báo riêng các mẫu số không hợp lệ. MASE dùng cặp trễ 24 giờ từ ngày bắt đầu có tải trong phần trước 01/07.
- Độ bao phủ 77,19%, độ rộng 155,89 kW. Không cam kết 80% trên chuỗi phụ thuộc thời gian. Ngày lễ chỉ 47,96%. Không áp dụng khoảng từng điểm trực tiếp cho tổng danh mục.
- Khách hàng khởi động muộn, cụm một thành viên và mô hình Ridge1 có cảnh báo điều kiện số cần xem riêng. Mốc 17–20h và 01–05h là cửa sổ phân tích, không phải định nghĩa biểu giá.
- Hist15 tốt hơn 0,36 kW trên kỳ cuối, p hiệu chỉnh 0,219. Không đổi cấu hình theo kết quả này. Kiểm chứng bổ sung Hist31 trên bốn cửa sổ cũ chỉ có tính mô tả. Thực nghiệm loại bỏ dùng Ridge100, không suy rộng sang cây.
- MLP dùng CPU scikit-learn. Máy có RTX 3060 nhưng Windows chặn nạp PyTorch. Không có số liệu GRU hoặc lợi ích tăng tốc. Trước triển khai cần dữ liệu mới, kiểm tra tốc độ trả số đo và đánh giá thay đổi hành vi.
