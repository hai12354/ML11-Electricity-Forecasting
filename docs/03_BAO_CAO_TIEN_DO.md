# Tiến độ và biên bản kiểm toán ML11

**Giai đoạn hiện tại.** Đã có thí nghiệm tham chiếu và sản phẩm trình diễn lịch sử. Đợt này tái sử dụng dự báo, điều tra sai số, cải thiện tài liệu và giao diện. Không có lần chọn mô hình mới. Chưa tìm thấy đề cương chính thức. Lộ trình năm tuần xuất phát từ README ban đầu, không phải xác nhận từ giảng viên.

## Đọc trạng thái

|Hạng mục|Có mã|Đã chạy|Kiểm thử hoặc đối chiếu|Kết luận|
|---|---|---|---|---|
|Đọc, gộp và kiểm toán UCI|Có|Có|Lưới, 0, năng lượng, SHA-256|Đạt kiểm tra nội bộ, nhãn cuối là giả định|
|Biến, phân cụm, dự báo cơ sở, Ridge, cây|Có|Có|Dấu mô hình, suy luận, 24 bước|Có kết quả, Ridge1 không phù hợp vận hành|
|MLP CPU|Có|Có|Trọng số, 24 đầu ra, lịch sử, khôi phục|Có bằng chứng trên scikit-learn|
|MLP PyTorch và GRU|Có|Chưa|Chưa|Không được xếp hạng|
|Chọn và đánh giá|Có|Có|Đọc lại dự báo, chỉ số và p|Đạt kiểm tra nhất quán. Bao phủ dưới mục tiêu|
|Ứng dụng|Có|Có|AppTest, Chromium và CSV|Đã kiểm tra lịch sử, chưa chạy trực tiếp|
|Sổ học tập|Có|Có|Tám kernel mới và kiểm tra đầu ra|Đã thực thi|
|PDF, Word và trình chiếu|Có|Có|Cấu trúc, ảnh, chữ và số liệu|Cần kiểm tra tại Office thực tế|
|Đề cương, thông tin nhóm|Không áp dụng|Chưa xác minh|Chưa|Không kết luận đủ điều kiện nộp|

Các mức 7/7, 6/6, 7/8, 6/8 trong [checklist gốc](../CHECKLIST.md) là số nhóm có bằng chứng tại lần bàn giao trước. Không xem đó là phần trăm điểm học phần hoặc tự nâng tỷ lệ theo số tệp mới.

## Tuần 1 · Đặt bài toán và xác minh nguồn

**Mục tiêu và cách làm.** Giải thích quyết định mua điện, phát hành 00h, kiểm tra dấu thập phân và ngày giờ theo khối, phát hiện số 0 và ngoại lệ. Đối chiếu bốn khoảng với năng lượng trước và sau gộp.

**Kết quả và tiêu chí.** 140.256 hàng, 370 điểm, 35.064 giờ. Đạt kiểm tra lưới liên tục và sai lệch tương đối điện năng dưới dung sai. [Kiểm toán](../results/experiments/audit.json), [từ điển](data_dictionary.md), sổ 01–02, [bài thử](../tests/test_ml11.py).

**Còn mở.** Nguồn không tách được hai giờ đổi mùa. Đối chiếu thêm tài liệu công tơ nếu có. Không khẳng định chính xác thời điểm đấu nối từ số dương đầu tiên.

## Tuần 2 · Đặc trưng và đối chứng

**Mục tiêu và cách làm.** Tạo 43 biến, hồ sơ trước 01/04 và chuẩn hóa chỉ bằng phần học. So K từ 2 đến 8. Dùng mốc giữ nguyên, mùa ngày và tuần, ETS, Ridge, cây tăng cường.

**Kết quả và tiêu chí.** Kiểm tra 24 bước khi thay toàn bộ tương lai, đối chiếu trễ và cửa sổ. Chọn K = 5 trên 369 điểm, giữ mã −1 cho điểm còn lại. S24 có MAE xác thực 55,06 kW. [Mã](../src/features.py), [bảng chọn](../results/metrics/validation.csv), sổ 03–04.

**Còn mở.** Cụm đơn và tháng học ít làm hạn chế suy rộng. [Ridge1 và ETS](../reports/audit_v2/RIDGE_ETS.md) ghi rõ lỗi ngoại suy, kiểm tra chuẩn hóa, cảnh báo số học và thiết kế kỳ mới. Không xóa mô hình bất lợi.

## Tuần 3 · Mạng, đánh giá và bất định

**Mục tiêu và cách làm.** Học mạng 24 đầu ra, so MAE, kiểm tra mở rộng, loại bỏ nhóm biến và ghép cặp khách hàng. Hiệu chỉnh riêng, ghi cấu hình trước khi dự báo cuối.

**Kết quả và tiêu chí.** [Khóa](../results/experiments/lock.json) và [bảng đối chiếu](../reports/audit_v2/replay.csv) cho Hist31 MAE 46,14 kW, MLP CPU 57,12. Kiểm tra mảng thực tế, so 10 cấu hình, 9 phép Wilcoxon, kiểm thử khôi phục và đơn vị. Các sổ 05–08 trình bày bằng chứng. Đỉnh bộ nhớ lượt thực nghiệm cũ 531,03 MiB, thời gian 51,38 giây sau khi chuẩn bị. Đây không phải thời gian chạy toàn bộ tài liệu.

**Còn mở.** Bao phủ chỉ 77,19%. PyTorch chưa chạy do Application Control. Không sửa bảo mật. Kiểm chứng Hist31 cuốn chiếu được tính bổ sung trên dữ liệu trước tháng 7. Không coi như chọn độc lập lần hai.

## Tuần 4 · Ứng dụng, học tập và kiểm thử

**Mục tiêu và cách làm.** Tách thành phần và giao diện, bộ nhớ đệm chỉ đọc, biểu đồ tương tác, cảnh báo trùng với hai cận, xuất dữ liệu gốc đã chọn. Tạo thêm hướng dẫn cá nhân và phân tích lỗi.

**Kết quả và tiêu chí.** [Ảnh thật](../reports/ui_preview/), [35 lượt đo](../reports/ui_preview/qa.json), [CSV từ Chromium](../reports/ui_preview/forecast.csv), [kiểm thử](../results/experiments/pytest.txt) và [thống kê sổ](../results/experiments/books.json). Tám sổ, 82 ô mã, 54 bảng và 38 hình. Sau mỗi đầu ra bảng/hình phải có sáu nhãn nhận xét ngay ở đầu ra trình bày tiếp theo. Kiểm tra nhãn là kiểm tra cấu trúc, không thay thế đọc chuyên môn.

**Còn mở.** Kiểm tra bằng Chromium ở kích thước giả lập không thay thế thiết bị cảm ứng thật. Chưa có luồng đo hiện tại, trình duyệt khác và thử tải nhiều người dùng. Kiểm tra thêm đăng nhập và quyền truy cập nếu triển khai ngoài lớp.

## Nội dung tuần 5 theo lộ trình ban đầu

**Mục tiêu.** Trình bày và tái lập. [Báo cáo](../reports/final/), [hướng dẫn](00_BAT_DAU_TU_DAY.md), [vấn đáp](../reports/VAN_DAP.md), [phân công](PHAN_CONG.md) và [tái lập](../REPRODUCIBILITY.md).

**Tiêu chí.** Có thể mở bản lịch sử không học lại, giải thích quy tắc chốt, truy vết số liệu và đọc được phần giới hạn. Xác nhận bố cục trên máy trình chiếu, thông tin cá nhân, khai báo AI và mẫu nộp sau khi nhận đề cương. Thiếu đề cương khiến chưa thể đối chiếu mẫu bắt buộc, công nghệ, số trang, mốc nộp, thang điểm và yêu cầu nhóm.

## Rủi ro kiểm toán

- **Đã kiểm tra.** Mốc hồ sơ trước nhãn, chuẩn hóa Ridge khớp phần học, kiểm thử trễ theo giờ và thay tương lai, bán kính từ tháng 9–10, phát lại ETS đúng hai cấu hình. Không phát hiện sử dụng trực tiếp giá trị ngày đích để tạo đặc trưng.
- **Giới hạn.** Sổ 01 đã khảo sát toàn nguồn. Tệp khóa cho thấy thứ tự mã, không chứng minh một quy trình mù tuyệt đối. Tập học chỉ một quý, cách lấy mẫu mạng và cây khác nhau, cửa sổ lồng nhau, khách hàng cùng chịu lịch. Không diễn giải như thí nghiệm nhân quả.
- **Cần tránh.** Không dùng ngày Giáng sinh để sửa cấu hình rồi báo lại cùng kỳ. Dữ liệu mới và kế hoạch đánh giá độc lập là điều kiện của vòng phát triển kế tiếp.
