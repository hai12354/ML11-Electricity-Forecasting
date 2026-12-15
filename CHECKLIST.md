# ML11 · Đối chiếu yêu cầu
Chưa tìm thấy đề cương chính thức trong kho và các tên tệp liên quan trên Drive. Chưa xác minh được thang điểm, khuôn mẫu, lịch nộp và quy tắc AI. Bảng dưới đối chiếu yêu cầu người dùng với lộ trình 5 tuần trong README ban đầu.
|Tuần yêu cầu|Tuần README|Phạm vi|Bằng chứng dự kiến|
|---|---|---|---|
|1|1–2|Kiểm toán, EDA, từ điển, tổng hợp, chia tập|WEEK1_ACCEPTANCE.md|
|2|2–3|Đặc trưng, phân cụm, mô hình cơ sở và học máy|WEEK2_ACCEPTANCE.md|
|3|4|Mạng, kiểm định, hiệu chỉnh, kiểm tra cuối|WEEK3_ACCEPTANCE.md|
|4|5|Ứng dụng, báo cáo, vấn đáp, tái lập|WEEK4_ACCEPTANCE.md|

Ban đầu chỉ có notebook khám phá, từ điển, báo cáo tuần đầu và hai tiện ích. Notebook thay đổi cục bộ được giữ tại .checkpoint, commit 31c0a7f trên nền b78eb5d. Các mô tả 96 bước và nhiều số đếm ô cũ trong README cần thống nhất. Chưa có chia tập, huấn luyện hoặc sản phẩm cuối kỳ.

## Nghiệm thu ngày 15/12/2026

Không tìm thấy đề cương qua kho dự án, tên tệp liên quan trên Drive và tìm kiếm thư liên quan đến đề cương ML11. Không quy đổi thành điểm môn học. Tỷ lệ dưới đây chỉ đếm đều các nhóm công việc trong từng biên bản, không thể hiện mức đáp ứng tiêu chí chính thức.

|Biên bản|Có bằng chứng|Tỷ lệ nội bộ|Mục còn mở|
|---|---:|---:|---|
|[Tuần 1](WEEK1_ACCEPTANCE.md)|7/7|100%|Giả định nhãn cuối khoảng đã công bố|
|[Tuần 2](WEEK2_ACCEPTANCE.md)|6/6|100%|Cảnh báo điều kiện số Ridge1 đã ghi nhận|
|[Tuần 3](WEEK3_ACCEPTANCE.md)|7/8|87,5%|PyTorch/CUDA, GRU chưa chạy|
|[Tuần 4 và nội dung tuần 5 theo README](WEEK4_ACCEPTANCE.md)|6/8|75%|Xem trực tiếp Office, đề cương và xác nhận nhóm|

### Dấu vết kiểm tra

- [Dữ liệu](results/experiments/audit.json) và [từ điển](docs/data_dictionary.md). Không tải lại nguồn. Nhãn giờ và số 0 được mô tả trong [DATA_CARD.md](DATA_CARD.md).
- [Cấu hình](results/experiments/lock.json), [lựa chọn](results/metrics/validation.csv) và [kiểm tra độc lập](results/metrics/test.csv). Chốt Hist31, MAE 46,1397 kW, RMSE 362,0742 kW, MASE 0,9097, WAPE 8,5745%. Khoảng có độ bao phủ 77,1858% và rộng 155,8919 kW.
- [Cụm](results/metrics/centers.csv), [cửa sổ](results/metrics/walk.csv), [loại bỏ](results/metrics/ablation.csv), [Wilcoxon](results/metrics/wilcoxon.csv) và [phân nhóm](results/metrics/groups.csv). Kết quả từng khách hàng dùng toàn bộ ngày kiểm tra.
- [Hiệu năng](results/experiments/time.json) ghi 51,38 giây cho lượt thực nghiệm chính sau chuẩn bị. Đỉnh bộ nhớ tiến trình 531,03 MiB. [Quan trắc](results/experiments/resources.csv) ghi tối đa CPU 92,8%, GPU 22% và 897 MiB VRAM toàn hệ thống. Không gán số này cho mô hình CPU.
- [Bằng chứng pytest](results/experiments/pytest.txt) có 57 kiểm thử đạt, 0 lỗi, 3 cảnh báo. So với 50 bài ban đầu, bảy bài mới xác minh dấu tệp, tính lại chỉ số, đối chiếu Giáng sinh, kiểm tra ảnh và CSV, bộ lọc rỗng, lỗi đọc dữ liệu và nhận xét trong sổ.
- [Tiến độ sau nâng cấp](docs/03_BAO_CAO_TIEN_DO.md) và [kiểm tra trên Chromium](reports/ui_preview/README.md) bổ sung chứng cứ cho các nhóm đã có. Vẫn cần kiểm tra trực tiếp bằng Office và đối chiếu đề cương.
- [Tài liệu](reports/final/) và [vấn đáp](reports/VAN_DAP.md). [Giới hạn và bước tiếp](NEXT_STEPS.md). Tệp nguồn, Parquet, mô hình, dự báo và .git được giữ. Xem results/experiments/cleanup.txt để biết các tệp tạm đã dọn.
