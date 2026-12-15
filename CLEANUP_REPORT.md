# ML11 · Báo cáo dọn dẹp và kiểm tra tính toàn vẹn

Đã giảm **42.004.542 byte (40.06 MiB, 4.72%)** sau khi tính cả các tệp báo cáo mới. Không thay đổi README.md, dữ liệu khóa hay lựa chọn mô hình.

|Toàn workspace|Trước|Sau|Giảm|
|---|---|---|---|
|Byte|890.298.891|848.294.349|42.004.542|
|MiB|849.06|809.00|40.06|
|Tệp|2.685|1.926|759|
|Thư mục|427|334|93|


Đã xóa 765 tệp cũ, thêm 6 tệp kiểm kê và báo cáo. Chênh lệch âm trong bảng biểu thị tăng dung lượng. Tính theo số byte logic, gồm các thư mục ẩn và chính báo cáo này, không tính thư mục gốc. 1 MiB = 1.048.576 byte.

**Ước tính cho GitHub** theo git ls-files -co --exclude-standard là 14.757.403 byte (14.07 MiB) trên 190 tệp nếu chọn toàn bộ tệp khả dụng. 13 tệp có trong chỉ mục Git, tương ứng 2.540.531 byte ở bản làm việc hiện tại. Các số này chưa tính nén Git, lịch sử và thay đổi ký tự xuống dòng.

## Theo thư mục

[Kiểm kê ban đầu và 30 tệp lớn](reports/cleanup/BEFORE.md) · [Tất cả thư mục](reports/cleanup/folders.csv) · [Tất cả loại tệp](reports/cleanup/extensions.csv). Dung lượng thư mục đã bao gồm các cấp con.

|Thư mục|Trước (byte)|Sau (byte)|Giảm (byte)|
|---|---|---|---|
|.checkpoint|4.693.225|4.693.225|0|
|.git|1.395.663|1.395.663|0|
|.packages|59.258.126|44.724.282|14.533.844|
|.pytest_cache|3.036|0|3.036|
|.streamlit|248|248|0|
|.vscode|262|262|0|
|app|84.147|32.304|51.843|
|data|729.157.306|729.157.306|0|
|docs|256.104|256.104|0|
|models|2.608.489|2.608.489|0|
|notebooks|3.488.809|3.488.809|0|
|outputs|27.409.258|225.495|27.183.763|
|reports|8.689.889|8.785.521|-95.632|
|results|52.736.503|52.725.911|10.592|
|scripts|289.761|111.421|178.340|
|src|89.368|25.466|63.902|
|tests|100.253|10.593|89.660|
|Tệp ở gốc|38.444|53.250|-14.806|


## Theo mục đích sử dụng

Các mục có thể giao nhau, ví dụ một hình có thể thuộc results. Không cộng các dòng để tính tổng.

|Nhóm|Trước (byte)|Sau (byte)|Giảm (byte)|
|---|---|---|---|
|Dữ liệu|729.157.306|729.157.306|0|
|Mô hình chính và phụ trợ|2.608.489|2.608.489|0|
|Notebook|3.488.809|3.488.809|0|
|Báo cáo cuối và Word học tập|3.547.659|3.547.659|0|
|Ảnh rời toàn kho|5.001.576|4.922.428|79.148|
|Kết quả thực nghiệm gồm bộ thử|52.736.503|52.725.911|10.592|
|Cache Python, pytest và phông|15.033.136|0|15.033.136|
|Git|1.395.663|1.395.663|0|


## 20 tệp lớn nhất còn lại

|Tệp|Byte|Lý do giữ|
|---|---|---|
|`data/raw/LD2011_2014.txt`|710.998.915|Nguồn UCI|
|`results/predictions/validation.npz`|24.228.078|Dự báo khóa|
|`results/predictions/test.npz`|24.212.602|Dự báo khóa|
|`data/processed/hourly.parquet`|18.158.391|Dữ liệu giờ|
|`.packages/streamlit/static/static/js/index.C1z8KpLA.js`|6.844.808|Thư viện chạy ngoại tuyến|
|`.packages/streamlit/static/static/js/index.BGga-hcS.js`|4.692.504|Thư viện chạy ngoại tuyến|
|`.packages/streamlit/static/static/js/index.xNQq3Ei5.js`|3.385.535|Thư viện chạy ngoại tuyến|
|`.packages/streamlit/static/static/js/index.DeB9iKFW.js`|2.605.161|Thư viện chạy ngoại tuyến|
|`notebooks/01_data_overview.ipynb`|2.330.189|Sổ có kết quả|
|`.checkpoint/notebooks/01_data_overview.ipynb`|2.232.250|Sao lưu độc lập|
|`.packages/altair/vegalite/v5/schema/vega-lite-schema.json`|1.847.283|Thư viện chạy ngoại tuyến|
|`.packages/altair/vegalite/v5/schema/core.py`|1.554.066|Thư viện chạy ngoại tuyến|
|`reports/final/Bao_cao.pdf`|1.215.503|Bản nộp|
|`.packages/altair/vegalite/v5/schema/channels.py`|1.177.684|Thư viện chạy ngoại tuyến|
|`reports/audit_v2/replay/metrics/groups.csv`|1.126.336|Bằng chứng kiểm toán|
|`results/metrics/groups.csv`|1.126.336|Chỉ số đã khóa|
|`models/MLP_CPU_last.joblib`|856.338|Mô hình và trạng thái đã khóa|
|`models/MLP_CPU.joblib`|855.540|Mô hình và trạng thái đã khóa|
|`results/smoke/models/MLP_CPU_last.joblib`|855.196|Bộ thử khôi phục|
|`results/smoke/models/MLP_CPU.joblib`|855.124|Bộ thử khôi phục|


## Vì sao giữ các tệp lớn

- **Dữ liệu.** Bản gốc UCI có 140.256 hàng và 371 cột gồm thời gian. Tệp giờ có 35.064 hàng, một mốc timestamp[ns] và 370 cột float32. Đã kiểm tra siêu dữ liệu Parquet, nén Snappy. Hai dấu SHA-256 khớp là bằng chứng dữ liệu, kiểu và giá trị trước và sau giống nhau. Không có tập đặc trưng CSV lớn chưa khóa để đổi sang ZSTD, không có ZIP dữ liệu thừa. Không đổi độ chính xác hay bớt khách hàng.
- **Mô hình.** Giữ Hist31 chính thức, Hist15, hai Ridge, hồ sơ K-Means, MLP_CPU tốt nhất và trạng thái MLP_CPU_last phục vụ tiếp tục huấn luyện, cùng intervals.npz. Các mốc cơ sở và ETS tính bằng công thức. Cuốn chiếu và loại bỏ đặc trưng lưu bảng riêng, không có kho trọng số dư theo từng lượt. Không nén joblib vì bộ chính thức đã khóa, bộ thử nhỏ còn dùng để kiểm tra khôi phục. Ứng dụng phát lại dự báo đã lưu.
- **Sổ học tập.** Giữ nguyên từng byte của cả tám sổ. Có 38 ảnh nhúng khác nhau, ảnh lớn nhất 297.279 byte. Bảng dài nhất có 372 thẻ hàng kể cả tiêu đề, phù hợp khi trình bày từ điển dữ liệu. Đầu ra văn bản luồng dài nhất chỉ 79 ký tự. Siêu dữ liệu cấp sổ chỉ chứa thông tin kernel và ngôn ngữ. Không xóa đầu ra hay giảm độ phân giải.
- **Báo cáo.** Trong từng gói Word cuối kỳ, PowerPoint và Word tự học có lần lượt 22, 15 và 6 ảnh khác nhau, không có bản nhúng trùng byte trong cùng gói. Kiểm tra ZIP thành công. PDF có 26 trang và 22 hình. Giữ nguyên các bản gốc vì cần bảo toàn bố cục, ghi chú, mục lục, phông và nội dung. Chưa kiểm tra lại bằng giao diện Office.
- **Trình chạy cục bộ.** Các gói JavaScript, lược đồ Altair và mã thư viện trong .packages đang hỗ trợ chạy ngoại tuyến. Chỉ xóa bytecode có mã nguồn tương ứng. Kho .checkpoint giữ phiên bản trước dự án. Không tự đồng bộ hoặc xóa thành phần trùng với .git.

## Quyết định dọn dẹp

[Danh mục đầy đủ trước dọn](reports/cleanup/inventory.csv.gz) chứa một hàng cho từng tệp, có SHA-256, kích thước, nhóm, quyết định và đại diện nhóm trùng. Giải nén GZIP, lọc cột decision bằng delete để xem từng tệp đã xóa. Nhãn keep nghĩa là bảo toàn đường dẫn, một số ảnh được nén lại và mã hỗ trợ được điều chỉnh. [Danh sách tệp nén](reports/cleanup/png.csv) ghi kích thước và SHA-256 sau nén.

|Nhóm đã xử lý|Tệp|Căn cứ|
|---|---:|---|
|Bytecode Python|748|Có tệp .py tương ứng, gồm 728 tệp của thư viện cục bộ|
|Bộ nhớ đệm pytest và chỉ mục phông|6|Năm tệp trong .pytest_cache và một fontlist. Đã dọn cả bản chỉ mục được tạo lại khi kiểm thử|
|Thư mục pytest-1797337086575202100|6|Một test.npz, ba bảng và hai trọng số nhỏ do test_resume tạo. Đã xác minh độc lập với models và results|
|Nhật ký cũ|5|browser.log, browser2.log, ui.log, streamlit_v2.log và publish_v2.log rỗng trong outputs. Có bằng chứng mới hoặc chỉ ghi khởi động|
|PNG nén lại|62|Giảm 79.148 byte trong 64 ảnh đã xét. Hai ảnh còn lại không nhỏ hơn nên giữ nguyên|

Không di chuyển tệp. Không có bằng chứng để xóa lịch sử IPython, bản trích báo cáo cũ outputs/before.txt hoặc báo cáo Tuần 1 đang được Git theo dõi. Giữ các nhật ký huấn luyện, sổ, kiểm thử và trình duyệt phục vụ truy vết. Hai tệp kiểm kê tạm do lần dọn này tạo đã được thu hồi sau khi xuất báo cáo.

**Ảnh.** Nén lại luồng IDAT bằng zlib. Đối chiếu CRC, dữ liệu sau giải nén, các khối ngoài IDAT, kích thước, chế độ màu, siêu dữ liệu và từng byte điểm ảnh. Giữ định dạng, đường dẫn, chữ và kích thước. Vẫn đủ 35 ảnh trang trên năm kích thước và ba ảnh phụ. Không dùng WebP hay thu nhỏ ảnh.

**98 nhóm trùng trước dọn.** Có 82 nhóm chỉ liên quan .git hoặc .checkpoint, 9 nhóm nội bộ thư viện, một nhóm tệp rỗng và hai nhóm giữa bản sao dự phòng với báo cáo Tuần 1 hoặc tiện ích môi trường. Giữ nguyên vai trò từng đường dẫn. Bốn nhóm còn lại gồm dự báo Test và ba CSV. Bản chính ở results, bản sao tạm pytest đã xóa. Ba CSV trong reports/audit_v2/replay/metrics là bằng chứng tính lại mà tests/test_audit_v2.py sử dụng. Các bản dự báo xác thực và kiểm tra khác nhau. Không có nhóm trùng SHA-256 của notebook, ảnh, hay trọng số chính thức cần gộp.

## Mã nguồn và môi trường

Đã rà 28 tệp Python bằng cây cú pháp và tìm tham chiếu trong mã, CLI, Streamlit, bài thử, tài liệu và sổ. Giữ scripts/case_study.py vì có điểm chạy tạo hình, giữ các kiểm thử do pytest tự khám phá. Không xóa mô-đun dựa trên số lần import. Bỏ nhập thừa trong run_all.py, scripts/case_study.py, scripts/teaching.py và scripts/verify.py. Giữ phép thử nạp PyMuPDF để chọn trình thông dịch phù hợp.

Trình chạy test cấp thư mục tạm riêng, tự thu hồi sau tiến trình pytest và tắt cache của pytest trong lệnh này. Không còn bản sao dự báo sau lượt thử. requirements.txt nhóm các phụ thuộc, khai báo trực tiếp Pillow và python-dateutil. ipykernel được ghim một lần trong requirements.txt, PyTorch 2.6.0 cu124 nằm ở environment.yml. Dùng riêng requirements.txt cho nhánh CPU, bổ sung torch khi dùng kiểm tra CUDA hay mạng PyTorch. Playwright và Chromium phục vụ kiểm tra trình duyệt riêng. Không gỡ cài đặt hay dọn bộ nhớ đệm Conda hoặc pip ngoài dự án.

Máy hiện có Pillow 13 trong khi Streamlit 1.45.1 khai báo Pillow dưới 12. Kiểm thử hiện tại đạt trên môi trường sẵn có. Chưa thử cài lại trên môi trường trắng hay chạy GRU. Khi cài mới cần để trình giải phụ thuộc chọn phiên bản tương thích với Streamlit.

## Xác minh sau dọn

|Kiểm tra|Kết quả và giới hạn|
|---|---|
|Toàn vẹn|Khớp 38/38 [dấu SHA-256](reports/audit_v2/protected.json) ở cả hai mốc, kể cả dữ liệu, trọng số, dự báo, các bảng và bản khóa. Mã mô hình trong lock.json cũng khớp|
|Điểm chạy|Python 3.11.18, run_all.py check và run_all.py test thành công. Biên dịch 28 tệp Python trong bộ nhớ và thử nạp 14 mô-đun chính|
|[Pytest](results/experiments/pytest.txt)|57 đạt, 0 lỗi, 3 cảnh báo trong 39,73 giây. Một cảnh báo API Altair từ Streamlit, hai cảnh báo cỡ lô của bài thử khôi phục. Bài thử dùng MLP tạm hai vòng trên mẫu nhỏ. Không huấn luyện lại mô hình dự án|
|Suy luận|Nạp 7 tệp joblib và 10 mảng khoảng dự báo. Tính lại cả 61 ngày × 370 điểm × 24 giờ cho mỗi cấu hình. 10/10 mảng dự báo khớp từng giá trị. Với riêng lô một ngày, MLP CPU lệch tối đa 0,0234375 kW trong dung sai số thực. Lặp đúng cỡ lô gốc cho chênh lệch 0|
|Hist31|MAE 46,14 kW, RMSE 362,07 kW, MASE 0,910, WAPE 8,57% và độ bao phủ 77,19%. Không chọn lại mô hình, không hiệu chỉnh lại khoảng|
|[Sổ và tài liệu](results/experiments/artifacts.json)|8 sổ, 82 ô mã đã chạy, 54 bảng, 38 biểu đồ. Đã kiểm tra nhận xét sáu mục sau 92 đầu ra, không chạy lại sổ. Word có 10 bảng và 22 hình, PDF đạt kiểm tra biên, PowerPoint có 15 trang kèm ghi chú. Sổ tay Word có 12 bảng và 6 hình. Đủ 130 câu vấn đáp|
|Ứng dụng|[HTTP 200](results/experiments/health.txt), AppTest đã kiểm tra 7 trang, bộ lọc rỗng, trạng thái lỗi và xuất CSV 24 giờ. Kiểm tra lại [35 bằng chứng Chromium](reports/ui_preview/qa.json) cùng CSV đã tải. Không chụp lại trình duyệt trong đợt này|
|Liên kết|Đã kiểm tra đích tệp nội bộ của liên kết Markdown trong tài liệu và sổ. Không kiểm tra URL mạng hay vị trí tiêu đề trong từng tệp|

## Phân phối dự án

- Đưa lên GitHub các mã nguồn, cấu hình công khai, 8 notebook, tài liệu, bảng kết quả, hình, báo cáo, slide, kiểm thử và bằng chứng kiểm toán đã chọn. Không có tệp lớn hơn 10 MiB trong danh sách dự kiến.
- Chỉ giữ trên máy .git, .checkpoint, .packages, dữ liệu, kho mô hình, dự báo, bộ thử và outputs ngoài tệp giữ chỗ. Có thể tải lại nguồn UCI, dựng lại dữ liệu giờ và tạo lại các bộ nhớ đệm. Cần lưu riêng trọn bộ 38 tệp có trong danh mục khóa để mở đúng bản tham chiếu trên máy khác. Chỉ clone mã sẽ thiếu dữ liệu dự báo cho ứng dụng.
- Đã bổ sung quy tắc bỏ qua khóa riêng, biến môi trường, tệp khóa Office, ảnh debug và thư mục thử ở gốc. Giữ config.toml công khai. Không dùng Git LFS, không sửa lịch sử, không commit hoặc push. Nhánh week-1/data-overview, HEAD b78eb5d, cây làm việc còn thay đổi và tệp chưa được theo dõi từ trước. README.md đã có thay đổi so với HEAD lúc nhận việc, SHA-256 đầu và cuối phiên giống nhau.
