# Tái lập ML11

## Phạm vi đã thực thi

Windows, Python 3.11.18 trong Conda ml11 tại E:\anaconda3\envs\ml11, CPU i3-10100F, RAM 8 GB. RTX 3060 12 GB được nvidia-smi nhận diện. Trình nạp PyTorch 2.6.0+cu124 báo WinError 4551 tại shm.dll hoặc thư viện phụ thuộc. Không thay đổi chính sách máy. Nhánh thực nghiệm dùng MLPRegressor trên CPU.

Máy chặn truy cập PyPI với WinError 10013. Thư mục cục bộ .packages chứa các mô-đun Python thuần lấy từ Anaconda có sẵn và gói python-pptx, XlsxWriter trong bộ đệm pip. Không sửa môi trường hệ thống. PyMuPDF để kiểm tra PDF chạy bằng Python Anaconda nền nếu ml11 không có. Có chênh lệch so với ràng buộc phân phối Streamlit 1.45.1 về Pillow và packaging trên máy hiện tại. Các bài thử ứng dụng là bằng chứng chạy cục bộ. Chưa kiểm chứng cài đặt mạng trong môi trường trắng. requirements.txt hướng dẫn bộ giải phụ thuộc cài trên máy mới.

## Tái kiểm tra bản đã khóa

Trên máy hiện tại chạy `python run_all.py evaluate-only` để ghi lại ba bảng ở `reports/audit_v2/replay/metrics`. Giữ nguyên `results/metrics`. Chạy `python run_all.py test` để so sánh ba bảng, kiểm tra 38 dấu SHA-256 và đọc các bằng chứng giao diện đã lưu. Muốn chụp mới, chạy `python scripts/browser_qa.py` bằng Python có Playwright và Chromium theo [hướng dẫn giao diện](reports/ui_preview/README.md). Sau khi có ảnh và các bảng phân tích, `python run_all.py report-only` dựng lại báo cáo, slide và sổ tay học cá nhân. Tài liệu này cần các tệp trong docs, reports/audit_v2 và reports/ui_preview.

Khi có bản bảo vệ và dự báo cuối, chế độ full và resume kiểm tra bản đã khóa trước khi dựng lại sổ và báo cáo. Không dùng cùng thư mục để thử cấu hình mới. Trên bản sao nghiên cứu chưa có kết quả, các bước huấn luyện bên dưới áp dụng cho lần chạy đầu tiên.

## Trình tự

1. Xem [README](README.md) để cài Python, đăng ký kernel ml11 và chuẩn bị UCI. Kiểm tra SHA-256 gốc bằng PowerShell `Get-FileHash data/raw/LD2011_2014.txt`. Giá trị là `d51565f2cb5a6b768d06ba1bbd3c084c6e2f3aab07f00c6f2dcb80e90175124b`.
2. Chạy `python run_all.py smoke` để kiểm tra quy trình rút gọn. Một lần đầu cần đọc toàn tệp cho Parquet dùng chung. Chọn mỗi điểm thứ 17, 6 ngày xác thực, 7 ngày hiệu chỉnh, 5 ngày kiểm tra. Không dùng số liệu thử trong báo cáo.
3. Chạy `python run_all.py full`. Giới hạn OMP 3, MKL và OpenBLAS 2. Tệp Parquet được kiểm tra dấu SHA-256. Hồ sơ khóa đến 31/03/2014. Đặc trưng tạo theo khối đến tám ngày khi suy luận. Để đối chiếu ngày chọn mẫu, dùng dãy chỉ số từ 01/04 cách ba ngày đến hết tháng 6. Không xáo trộn.
4. Chạy `python run_all.py resume` sau gián đoạn. Mạng khôi phục trạng thái tối ưu và lịch sử từ models/MLP_CPU_last.joblib. Các cây và Ridge chạy lại nếu gián đoạn trước bản lưu dự báo. Khi đã có lock.json và test.npz phù hợp, dùng lại dự báo. Không tự ý sửa bản khóa hay dùng lại trọng số cũ cho thí nghiệm khác.
5. `python run_all.py evaluate-only` đọc mảng NumPy gồm actual, days, scale, cluster, customers, p_TÊN và q_TÊN. Trục dự báo lần lượt là ngày, khách hàng, bước. Cận dưới bằng max(0, p − q), cận trên p + q. `python run_all.py report-only` cần bảng CSV, tệp dự báo và phông Times New Roman trong C:/Windows/Fonts hoặc thư mục ML11_FONTS có times.ttf, timesbd.ttf.
6. `python run_all.py test` kiểm tra lại hiện vật, máy chủ trên cổng 8587 và pytest. Xem [dấu vết](results/experiments/), [các bảng](results/metrics/), [biểu đồ](results/figures/). Tệp kiểm toán dst_raw.csv là đối chiếu bổ sung trực tiếp từ các dòng Chủ nhật cuối tháng 3 và 10, 00–03h59. Tệp dst.csv dùng lưới giờ tập học.
7. Khi muốn tái huấn luyện từ đầu, dùng bản sao riêng với mã và dữ liệu gốc, không chép models, results hoặc dữ liệu đã xử lý. Không thay đổi lần kiểm tra đã chốt. Chỉ tải mô hình joblib từ nguồn tin cậy. Cấu hình tham chiếu là CPU. Nhánh PyTorch là mã nghiên cứu riêng, cần môi trường được phép tải thư viện, kiểm tra GPU và cập nhật tài liệu theo kết quả mới trước khi dùng.

## Cách đọc bằng chứng

[Thời gian](results/experiments/time.json) tính từ sau kiểm tra dữ liệu đến khi xuất chỉ số, không gồm tạo tài liệu hoặc lượt bổ sung Hist31. [Mẫu tài nguyên](results/experiments/resources.csv) ghi khoảng bốn giây một lần, CPU/GPU và VRAM toàn máy, RSS theo tiến trình. [Thời gian huấn luyện](results/metrics/validation.csv) là thời gian fit cho cây và Ridge, xử lý trạng thái cho ETS và tổng thời gian vòng gồm đánh giá cho mạng. Không cộng các số này thành tổng thời gian dự án.

Kiểm tra tái lập đã thực hiện bằng suy luận lại ngày đầu, dựng lại bảng từ toàn bộ dự báo, khôi phục mạng thử, chạy lại sổ và xác minh hiện vật. Không cam kết giống từng bit trên phần cứng hoặc phiên bản thư viện khác. Không dùng kết quả tháng 11–12 để tinh chỉnh.
