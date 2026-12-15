# Bắt đầu từ đây · ML11

**Câu trả lời trong 30 giây.** Lúc 00h, hệ thống dùng số đo đến hết hôm qua và lịch đã biết để ước tính công suất của từng giờ hôm nay cho 370 điểm đo. Mỗi dự báo có hai cận. Mô hình Hist31 được chọn trước khi mở kỳ đánh giá cuối. Trên dữ liệu tháng 11–12/2014, sai số tuyệt đối trung bình là 46,14 kW. Dự báo giảm lỗi so với việc lặp hôm qua nhưng bỏ sót nhiều thay đổi vào ngày lễ.

Dự án đã qua giai đoạn huấn luyện và đang ở bước kiểm toán, trình diễn và chuẩn bị bảo vệ. Đây là **kiểm thử lịch sử**. Chưa có dữ liệu trực tiếp, kết quả GPU hay xác nhận theo đề cương chính thức.

## Mở đúng tệp theo nhu cầu

|Muốn làm gì|Mở ở đâu|Tự kiểm tra|
|---|---|---|
|Hiểu từ đầu|[01 · Tổng quan](01_TONG_QUAN_DE_TAI.md)|Giải thích được vì sao bốn số kW phải lấy trung bình|
|Đọc mã|[02 · Quy trình](02_QUY_TRINH_XU_LY.md) và [src](../src/)|Theo dấu một ngày từ tệp gốc tới biểu đồ|
|Xem tiến độ|[03 · Báo cáo tiến độ](03_BAO_CAO_TIEN_DO.md)|Phân biệt đã chạy với mới có mã|
|Đọc kết quả|[04 · Phân tích](04_PHAN_TICH_KET_QUA.md)|So sánh Hist31, Hist15, S24 và giải thích ngày lễ|
|Trả lời phản biện|[Sổ tay thuật toán](06_THUAT_TOAN.md) và [Vấn đáp](../reports/VAN_DAP.md)|Tính được một ví dụ rồi liên hệ số liệu thật|
|Nói về việc tiếp theo|[05 · Hướng phát triển](05_HUONG_PHAT_TRIEN.md)|Nêu một thay đổi và cách đánh giá độc lập|
|Trình bày|[PDF](../reports/final/Bao_cao.pdf), [Word](../reports/final/Bao_cao.docx), [slide](../reports/final/Thuyet_trinh.pptx)|Mở PDF để xem bố cục, mở ghi chú từng slide để luyện nói|
|Học ngoại tuyến|[Hướng dẫn cá nhân](../reports/study/HUONG_DAN_HIEU_TOAN_BO_DE_TAI.docx)|Dùng mục lục để chuyển giữa các bài|

## Mở ứng dụng trong Anaconda Prompt

```bat
conda activate ml11
cd /d D:\ML11-Electricity-Forecasting
python run_all.py app
```

Mở địa chỉ máy cục bộ được in ra. Trong **Dự báo 24 giờ**, chọn MT_362, ngày 25/12/2014 và Hist31. Đọc đường thực đo, dải dự báo và số giờ ngoài khoảng. So với 11/12. Đổi sang MT_279 để thấy một trường hợp hoàn toàn khác. Tải CSV rồi thử tính trung bình cột sai số tuyệt đối. Nhấn Ctrl+C trong cửa sổ chạy khi kết thúc.

## Lịch tự học bảy ngày

1. **Nghiệp vụ.** Đọc tài liệu 01 và [sổ 01](../notebooks/01_data_overview.ipynb). Tính kWh từ bốn số 15 phút. Nói rõ đầu vào, đầu ra và người sử dụng.
2. **Dữ liệu.** Mở [sổ 02](../notebooks/02_eda_preprocessing.ipynb). Vẽ một trục thời gian, chỉ ra 00h15 thuộc giờ nào và vì sao không điền mọi số 0.
3. **Biến và nhóm.** Đọc [sổ 03](../notebooks/03_features_clusters.ipynb). Tính trễ cho bước 24 và giải thích vì sao MT_178 đứng ngoài năm cụm.
4. **Thuật toán.** Mở [sổ 04](../notebooks/04_baselines_ml.ipynb), [sổ 05](../notebooks/05_deep_learning.ipynb) và tài liệu 06. Tính S24, một lần cập nhật ETS và một nút mạng. Phân biệt CPU đã chạy và GRU mới có mã.
5. **Thiết kế thực nghiệm.** Mở [sổ 06](../notebooks/06_walk_ablation.ipynb). Viết các mốc học, chọn, hiệu chỉnh và kiểm tra từ trí nhớ. Giải thích tại sao không chọn lại bằng tháng 12.
6. **Sai số và rủi ro.** Mở [sổ 07](../notebooks/07_interval_evaluation.ipynb) và [sổ 08](../notebooks/08_errors_conclusion.ipynb). Tính MAE, RMSE và độ bao phủ. Tự kể lại nghiên cứu Giáng sinh bằng ba con số.
7. **Bảo vệ thử.** Dành hai phút cho bài toán, ba phút cho phương pháp, ba phút cho kết quả và hai phút trình diễn. Tự trả lời nhóm câu hỏi phản biện cuối tài liệu trước khi xem đáp án.

Có thể đọc đầu ra đã lưu ngay trong VS Code. Khi cần chạy lại, chọn Python (ML11) và chạy từ đầu. Lệnh `python run_all.py notebooks` tạo lại các sổ từ mã sinh. Lưu ghi chú cá nhân ở tệp riêng. Không cần dùng chế độ huấn luyện để học.
