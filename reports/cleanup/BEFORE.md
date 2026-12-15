# Đo trước khi dọn ML11

Quét đệ quy cả tệp ẩn và kho Git, không theo liên kết. Không gặp điểm nối hay lỗi đọc. Dung lượng tính theo byte nội dung tệp, chưa tính phần cấp phát của hệ thống tệp. Số thư mục không tính gốc. Báo cáo được tạo sau mốc đo.

890.298.891 byte, 2.685 tệp, 427 thư mục. Đã đọc và tính SHA-256 từng tệp. Khớp đủ 38 tệp khóa. Có 98 nhóm trùng, gồm cả tệp rỗng và các tài nguyên độc lập của thư viện.

[Danh mục trước dọn](inventory.csv.gz) là CSV UTF-8 nén GZIP, có đường dẫn, kích thước, mã SHA-256, phân loại, quyết định, đại diện từng nhóm trùng và trạng thái theo dõi. Cột duplicate_reference chỉ dùng đối chiếu nội dung. Với tệp rỗng, thư viện và kho sao lưu, từng đường dẫn vẫn có vai trò riêng. Mọi bản lưu và bằng chứng kiểm toán được giữ.

## Phân loại và danh sách xử lý

|Nhóm|Tệp|Byte|
|---|---|---|
|archive|203|6.088.888|
|cache|754|15.033.136|
|duplicate-evidence|3|1.129.692|
|keep|98|7.664.630|
|locked|38|781.496.894|
|lossless-candidate|64|4.591.406|
|reproducible-test|24|2.291.544|
|runtime-local|1487|44.724.282|
|temporary|11|27.071.202|
|uncertain|3|207.217|


Dự kiến dọn 765 tệp có nhãn delete, tổng 42.104.338 byte. Các bản bytecode có mã nguồn. Bản dự báo và ba CSV của pytest khớp tệp chính thức. Hai trọng số tạm do test_resume tạo riêng. Nhật ký trình duyệt cũ đã có kết quả thay thế. Giữ lịch sử IPython và bản trích báo cáo trước nâng cấp do chưa xác minh được nhu cầu lưu trữ. Không có ứng viên xóa vì nghi mã chết.

## 30 tệp lớn nhất

|Tệp|Byte|
|---|---|
|`data/raw/LD2011_2014.txt`|710.998.915|
|`results/predictions/validation.npz`|24.228.078|
|`outputs/pytest-1797337086575202100/test_replay0/predictions/test.npz`|24.212.602|
|`results/predictions/test.npz`|24.212.602|
|`data/processed/hourly.parquet`|18.158.391|
|`.packages/streamlit/static/static/js/index.C1z8KpLA.js`|6.844.808|
|`.packages/streamlit/static/static/js/index.BGga-hcS.js`|4.692.504|
|`.packages/streamlit/static/static/js/index.xNQq3Ei5.js`|3.385.535|
|`.packages/streamlit/static/static/js/index.DeB9iKFW.js`|2.605.161|
|`notebooks/01_data_overview.ipynb`|2.330.189|
|`.checkpoint/notebooks/01_data_overview.ipynb`|2.232.250|
|`.packages/altair/vegalite/v5/schema/vega-lite-schema.json`|1.847.283|
|`.packages/altair/vegalite/v5/schema/__pycache__/core.cpython-311.pyc`|1.555.154|
|`.packages/altair/vegalite/v5/schema/core.py`|1.554.066|
|`reports/final/Bao_cao.pdf`|1.215.503|
|`.packages/altair/vegalite/v5/schema/channels.py`|1.177.684|
|`outputs/pytest-1797337086575202100/test_replay0/metrics/groups.csv`|1.126.336|
|`reports/audit_v2/replay/metrics/groups.csv`|1.126.336|
|`results/metrics/groups.csv`|1.126.336|
|`.packages/altair/vegalite/v5/schema/__pycache__/channels.cpython-311.pyc`|1.062.786|
|`models/MLP_CPU_last.joblib`|856.338|
|`models/MLP_CPU.joblib`|855.540|
|`outputs/pytest-1797337086575202100/test_resume0/MLP_CPU_last.joblib`|855.228|
|`results/smoke/models/MLP_CPU_last.joblib`|855.196|
|`outputs/pytest-1797337086575202100/test_resume0/MLP_CPU.joblib`|855.156|
|`results/smoke/models/MLP_CPU.joblib`|855.124|
|`.packages/streamlit/static/static/js/index.BpILzHf_.js`|852.495|
|`.packages/streamlit/static/static/js/index.BFz9U2y0.js`|852.045|
|`.checkpoint/.git/objects/cd/169f9a12afa639d88416d120dafbb03f3d4648`|846.407|
|`.git/objects/cd/169f9a12afa639d88416d120dafbb03f3d4648`|846.407|


## 20 thư mục lớn nhất

|Thư mục, gồm thư mục con|Byte|
|---|---|
|`data`|729.157.306|
|`data/raw`|710.998.915|
|`.packages`|59.258.126|
|`results`|52.736.503|
|`results/predictions`|48.440.680|
|`.packages/streamlit`|29.365.974|
|`outputs`|27.409.258|
|`outputs/pytest-1797337086575202100`|27.052.678|
|`outputs/pytest-1797337086575202100/test_replay0`|25.342.294|
|`outputs/pytest-1797337086575202100/test_replay0/predictions`|24.212.602|
|`.packages/streamlit/static`|23.457.487|
|`.packages/streamlit/static/static`|23.454.631|
|`.packages/streamlit/static/static/js`|20.391.242|
|`data/processed`|18.158.391|
|`.packages/altair`|9.312.379|
|`reports`|8.689.889|
|`.packages/altair/vegalite`|8.571.367|
|`.packages/altair/vegalite/v5`|8.565.539|
|`.packages/altair/vegalite/v5/schema`|8.100.217|
|`.packages/reportlab`|5.505.396|


## Theo phần mở rộng

|Loại|Byte|
|---|---|
|`.txt`|711.068.441|
|`.npz`|73.321.986|
|`.js`|20.399.178|
|`.parquet`|18.158.391|
|`.py`|16.901.391|
|`.pyc`|14.917.539|
|`.joblib`|5.786.164|
|`.ipynb`|5.721.059|
|`.png`|4.892.199|
|`(none)`|3.912.019|
|`.csv`|3.780.140|
|`.json`|2.018.386|
|`.woff2`|1.752.212|
|`.docx`|1.596.627|
|`.pdf`|1.215.503|
|`.pptx`|850.089|
|`.pfb`|839.863|
|`.ttf`|768.488|
|`.sfd`|519.634|
|`.md`|446.763|
|`.pyi`|348.469|
|`.woff`|303.116|
|`.emf`|268.496|
|`.sqlite`|172.032|
|`.gif`|101.906|
|`.css`|90.104|
|`.sample`|51.654|
|`.log`|36.802|
|`.xml`|22.821|
|`.afm`|18.669|
|`.svg`|7.471|
|`.pack`|5.914|
|`.idx`|2.368|
|`.html`|1.837|
|`.yml`|585|
|`.toml`|248|
|`.tag`|191|
|`.rev`|136|
|`.typed`|0|
