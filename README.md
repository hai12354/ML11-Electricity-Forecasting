# ML11 — Dự báo phụ tải điện 24 giờ tới

## Tiến độ hiện tại

**Tuần 1 đã có đủ bốn sản phẩm chuyên môn.** Phần xác nhận môi trường và quy trình GitHub của cả nhóm vẫn đang mở.

| Trạng thái | Công việc | Minh chứng |
| --- | --- | --- |
| Hoàn thành | Chốt mục tiêu dự báo 24 giá trị công suất theo giờ cho mỗi điểm đo và khoảng dự báo 80% | [Báo cáo tuần 1](docs/Bao_cao_tuan_1_ML11.docx) |
| Hoàn thành | Tải và kiểm tra dữ liệu UCI gồm 140.256 mốc, một cột thời gian và 370 chuỗi phụ tải | [Notebook đã chạy](notebooks/01_data_overview.ipynb) |
| Hoàn thành | Lập từ điển đủ 371 cột | [Từ điển dữ liệu](docs/data_dictionary.md) |
| Hoàn thành | Chuẩn bị kho mã, cấu hình môi trường và mã tải, kiểm tra dữ liệu | [Cấu hình môi trường](environment.yml) · [Thư mục tiện ích](scripts/) |
| Hoàn thành | Phân tích khám phá sơ bộ và lưu kết quả thực thi | 26 ô mã, 32 bảng và 15 hình trong 66,47 giây. Xem mục 15. |

### Tuần 1 còn cần xác nhận

- [ ] Xác nhận cả ba thành viên đã kiểm tra môi trường trên máy sẽ dùng, mở được Notebook bằng Python 3.11 và đọc được tệp dữ liệu cục bộ.
- [ ] Xác nhận cả nhóm đã thống nhất cách tạo nhánh, mở yêu cầu gộp mã (Pull Request) và duyệt thay đổi theo mục 9.

### Các bước tiếp theo

- **Tuần 2:** Xác minh nhãn khoảng đo và quy ước giờ mùa hè, rà soát đoạn 0 và đỉnh tải, kiểm tra tổng hợp theo giờ, chia tập theo thời gian và xây dựng dự báo cơ sở. Dùng kết quả phân tích sơ bộ tuần 1 để đối chiếu.
- **Tuần 3–5:** Tạo đặc trưng, phân cụm, huấn luyện và đánh giá mô hình, rồi xây dựng bảng điều khiển dự báo.

## 1. Giới thiệu đề tài

ML11 dự báo phụ tải điện của từng khách hàng trong 24 giờ tiếp theo từ lịch sử tiêu thụ. Nhóm sẽ xây dựng quy trình từ xử lý chuỗi thời gian đến so sánh mô hình và trình bày dự báo trên dashboard. Dữ liệu gốc có độ phân giải 15 phút. Nếu giữ độ phân giải này, mỗi lần dự báo trả về 96 giá trị cho mỗi khách hàng.

> **Phạm vi ML11 đã chốt cho phiên bản hiện tại.** Nhóm dự báo **24 giá trị công suất trung bình theo giờ (kW)** cho mỗi khách hàng trong 24 giờ tiếp theo, kèm **khoảng dự báo 80% cho từng giờ**. Bước 15 phút ở đoạn trên mô tả dữ liệu nguồn. Phương án trả 96 giá trị là phương án từng được cân nhắc.

**Mục tiêu đề xuất tuần 1.** Dự báo công suất trung bình theo giờ cho từng khách hàng, đánh giá sai số và độ bao phủ khoảng dự báo 80%, rồi phát cảnh báo khi số đo thực nằm ngoài khoảng. Xem [báo cáo Word tuần 1](docs/Bao_cao_tuan_1_ML11.docx) và [từ điển dữ liệu đầy đủ](docs/data_dictionary.md).

## 2. Công nghệ sử dụng

| Công nghệ | Công dụng |
| --- | --- |
| Python 3.11 | Môi trường chung của nhóm |
| Pandas, NumPy | Đọc dữ liệu, xử lý thời gian và tính toán |
| tqdm | Hiển thị tiến độ đọc từng phần và tính thống kê |
| python-docx | Tạo báo cáo Word tuần 1. Gói này chỉ dùng khi tạo báo cáo |
| Scikit-learn, LightGBM | Phân cụm K-Means, mô hình học máy và đánh giá |
| Statsmodels | Phân tích chuỗi thời gian và xây dựng mô hình cơ sở |
| PyTorch, CUDA | Phát triển mô hình học sâu, tăng tốc trên GPU NVIDIA |
| Jupyter Notebook, Streamlit | Khám phá dữ liệu và xây dựng dashboard |
| Git, GitHub | Quản lý phiên bản và duyệt thay đổi |

LightGBM và Streamlit thuộc các phần việc tiếp theo. Lệnh cài hai gói này nằm ở mục 6 vì chúng chưa có trong `requirements.txt`.

## 3. Cấu trúc thư mục

```text
ML11-Electricity-Forecasting/
├── data/
│   ├── raw/ (tệp LD2011_2014.txt lưu cục bộ)
│   └── processed/
├── docs/
│   ├── data_dictionary.md
│   └── Bao_cao_tuan_1_ML11.docx
├── notebooks/
│   └── 01_data_overview.ipynb
├── outputs/
├── scripts/
│   ├── check_environment.py
│   └── download_data.py
├── src/
├── .gitignore
├── environment.yml
├── requirements.txt
└── README.md
```

| Thư mục | Nội dung |
| --- | --- |
| `data/` | Dữ liệu cục bộ của dự án |
| `data/raw/` | Dữ liệu UCI nguyên bản sau khi giải nén |
| `data/processed/` | Dữ liệu sạch và dữ liệu trung gian |
| `docs/` | Từ điển dữ liệu và báo cáo đề xuất tuần 1 |
| `notebooks/` | Notebook khám phá dữ liệu, thử nghiệm và đánh giá |
| `outputs/` | Biểu đồ, dự báo và mô hình lưu cục bộ |
| `scripts/` | Lệnh tải và xác minh dữ liệu, cùng bài kiểm tra môi trường |
| `src/` | Mã Python dùng chung cho các bước xử lý và mô hình |

Các thư mục trống được giữ bằng `.gitkeep`. `requirements.txt` liệt kê thư viện Python. `environment.yml` mô tả cấu hình Conda cho Windows x64 có GPU NVIDIA, dùng bản CUDA 12.4.

## 4. Tải và mở dự án

Cài Git và VS Code. Mở Terminal tại thư mục bạn muốn chứa dự án, rồi chạy:

```powershell
git clone https://github.com/hai12354/ML11-Electricity-Forecasting.git
cd ML11-Electricity-Forecasting
code .
```

Nếu Terminal chưa nhận lệnh `code`, mở VS Code, chọn **File → Open Folder** và chọn thư mục vừa clone. Cài hai tiện ích **Python** và **Jupyter** của Microsoft. Chạy các lệnh còn lại từ thư mục gốc của dự án.

Trong thời gian nhánh tuần 1 chờ gộp, chuyển sang bản có đủ sản phẩm bằng `git switch --track origin/week-1/data-overview` sau khi clone. Nếu nhánh đã tồn tại cục bộ, dùng `git switch week-1/data-overview`.

## 5. Cài đặt môi trường

Chọn một phương án và giữ nguyên môi trường đó khi cài thư viện, chạy mã và làm notebook. Các lệnh bên dưới dành cho Windows x64.

### Phương án A — Anaconda

Trong **Anaconda Prompt**, tại thư mục dự án, tạo môi trường Python 3.11:

```bat
conda create --name ml11 python=3.11 pip
conda activate ml11
python --version
```

Nếu đã có môi trường `ml11`, dùng `conda activate ml11` và kiểm tra Python là 3.11.x. Sau khi kích hoạt, chạy **một** lệnh cài PyTorch ở mục 6, rồi cài các thư viện dự án:

```bat
python -m pip install -r requirements.txt
python -m pip check
```

### Phương án B — Python venv

Cài CPython 3.11 64-bit cùng trình khởi chạy Python cho Windows. Trong PowerShell, tạo và kiểm tra môi trường:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe --version
```

Nếu máy dùng lệnh `python`, kiểm tra `python --version` là 3.11.x rồi chạy `python -m venv .venv`. Chạy **một** lệnh cài PyTorch dành cho venv ở mục 6, rồi cài các thư viện:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
```

Các lệnh gọi trực tiếp Python trong `.venv`, nên có thể chạy bằng PowerShell mà không cần kích hoạt môi trường.

## 6. Sử dụng CPU, GPU, VS Code và Jupyter

### Cài PyTorch

Nếu dùng CPU, chạy lệnh tương ứng với môi trường đã chọn:

```powershell
# Conda đã kích hoạt
python -m pip install "torch==2.6.0+cpu" --index-url https://download.pytorch.org/whl/cpu

# Python venv
.\.venv\Scripts\python.exe -m pip install "torch==2.6.0+cpu" --index-url https://download.pytorch.org/whl/cpu
```

Nếu dùng GPU NVIDIA, chạy `nvidia-smi` để kiểm tra máy nhận GPU và driver hỗ trợ CUDA 12.4. Gói PyTorch đã kèm thư viện CUDA cần thiết để chạy. Chạy lệnh tương ứng:

```powershell
# Conda đã kích hoạt
python -m pip install "torch==2.6.0+cu124" --index-url https://download.pytorch.org/whl/cu124

# Python venv
.\.venv\Scripts\python.exe -m pip install "torch==2.6.0+cu124" --index-url https://download.pytorch.org/whl/cu124
```

Sau khi cài `requirements.txt`, chạy lệnh phù hợp. Chế độ CUDA thực hiện phép nhân ma trận trên GPU và đối chiếu với NumPy.

```powershell
# Conda đã kích hoạt
python scripts/check_environment.py --device cpu
python scripts/check_environment.py --device cuda

# Python venv
.\.venv\Scripts\python.exe scripts/check_environment.py --device cpu
.\.venv\Scripts\python.exe scripts/check_environment.py --device cuda
```

Chọn `--device cpu` trên máy CPU. Khi làm phần mô hình cây hoặc dashboard, cài thêm LightGBM và Streamlit vào môi trường đang dùng:

```powershell
# Conda đã kích hoạt
python -m pip install lightgbm streamlit

# Python venv
.\.venv\Scripts\python.exe -m pip install lightgbm streamlit
```

### Chạy notebook tuần 1 trong VS Code

Mỗi thành viên cài hai tiện ích **Python** và **Jupyter** của Microsoft trong VS Code, chuẩn bị thư viện theo mục 5–6 và tải dữ liệu cục bộ theo mục 7. Với Conda, chạy các lệnh sau trong Anaconda Prompt từ thư mục gốc dự án:

```powershell
conda activate ml11
python -m pip install jupyterlab==4.5.6 ipykernel==7.2.0
python -m ipykernel install --user --name ml11 --display-name "Python (ML11)"
python -m jupyter_client.kernelspecapp list
```

Nếu dùng `.venv`, chạy lệnh cài bằng `.\.venv\Scripts\python.exe` rồi đăng ký bằng `.\.venv\Scripts\python.exe -m ipykernel install --user --name ml11-venv --display-name "Python (ML11 venv)"`.

1. Mở thư mục dự án trong VS Code. Dùng **Ctrl+Shift+P → Python: Select Interpreter** và chọn Conda `ml11` hoặc trình thông dịch `.venv` đã cài thư viện.
2. Mở [notebook tổng quan dữ liệu tuần 1](notebooks/01_data_overview.ipynb), bấm **Select Kernel → Jupyter Kernel** và chọn **Python (ML11)**. Có thể chọn môi trường Conda ML11 tương ứng từ **Python Environments**. Nếu dùng `.venv`, chọn **Python (ML11 venv)**.
3. Bấm **Run All** để chạy từ đầu trên máy mình, hoặc **Shift+Enter** để chạy từng ô. Dùng **Ctrl+S** để lưu kết quả trong notebook. Notebook chạy bằng CPU, đọc mỗi phần tối đa 2.048 dòng. Các bảng mẫu hiển thị mốc thời gian và sáu khách hàng đại diện; lượt kiểm tra xét đủ 371 cột. Có thể mở bảng thống kê 370 khách hàng ngay trong notebook.
4. Kiểm tra nội dung hiển thị và danh sách tệp đã stage trước khi chia sẻ. Dữ liệu đầy đủ nằm trong `data/raw/` và được Git bỏ qua.

Nếu tệp mở dưới dạng văn bản, dùng **Reopen Editor With… → Jupyter Notebook**. Nếu chưa thấy kernel, kiểm tra phần mở rộng Python và Jupyter đã bật, rồi chạy `python -m jupyter_client.kernelspecapp list` từ đúng môi trường Python. `data/raw/LD2011_2014.txt` phải có trên máy trước khi bấm **Run All**. Bản notebook hiện tại dùng khoảng **395,93 MiB** dung lượng tạm trong lúc tính thống kê.

## 7. Tải bộ dữ liệu

Tải gói ZIP từ trang [UCI ElectricityLoadDiagrams20112014](https://archive.ics.uci.edu/dataset/321/electricityloaddiagrams20112014). Bộ dữ liệu gồm số đo phụ tải của 370 khách hàng theo chu kỳ 15 phút. ZIP khoảng 249 MB và tệp dữ liệu sau giải nén khoảng 678 MB.

Artur Trindade công bố bộ dữ liệu năm 2015 theo giấy phép **CC BY 4.0 (Ghi công 4.0 Quốc tế)**. Tệp đo công suất theo giờ địa phương Bồ Đào Nha, từ **01/01/2011 00:15** đến **01/01/2015 00:00**, đơn vị **kW**. Tiêu đề cột thời gian để rỗng, các cột phụ tải giữ tên `MT_001`–`MT_370`. Tệp dùng dấu chấm phẩy để tách cột và dấu phẩy thập phân.

Chạy từ thư mục gốc dự án. Script chỉ dùng thư viện chuẩn Python. Lần tải đầu cần khoảng 1 GB dung lượng trống cho ZIP và tệp giải nén.

```powershell
python scripts/download_data.py
git check-ignore -v data/raw/LD2011_2014.txt
```

Script tải ZIP từ UCI, giải nén `LD2011_2014.txt` vào `data/raw/` và dọn các tệp tạm. Nếu tệp dữ liệu đã có, script chỉ kiểm tra tệp đó. Script đọc từng bản ghi để xác minh số dòng, tên và số cột, định dạng thời gian, bước 15 phút và khả năng đọc mọi giá trị phụ tải dưới dạng số thực hữu hạn. Nếu kiểm tra thất bại, script trả mã lỗi và giữ nguyên tệp có sẵn để đối chiếu.

Có thể tải ZIP thủ công từ trang UCI, đặt `LD2011_2014.txt` vào `data/raw/` rồi chạy cùng lệnh kiểm tra. Git bỏ qua dữ liệu tải về. Xem [Từ điển dữ liệu](docs/data_dictionary.md) để biết cấu trúc và quy ước của tệp gốc.

Sau khi dữ liệu đã sẵn sàng, chạy bước khai phá dữ liệu và tiền xử lý theo giờ:

```powershell
.\.venv\Scripts\python.exe src/eda.py
```

Kết quả gồm:

- Dữ liệu theo giờ: `data/processed/electricity_hourly.parquet`
- Biểu đồ EDA: `outputs/`
- Báo cáo Markdown: `note/EDA_REPORT.md`
- Notebook khám phá: `notebooks/01_eda.ipynb`

## 8. Phân công công việc

| Thành viên | Phụ trách |
| --- | --- |
| 1 | Tải và kiểm tra dữ liệu, khám phá dữ liệu (EDA), tiền xử lý, xây dựng mô hình cơ sở |
| 2 | Tạo đặc trưng, phân cụm K-Means, huấn luyện và so sánh các mô hình học máy |
| 3 | Xây dựng mô hình học sâu, tổng hợp đánh giá, làm dashboard Streamlit và quản lý tiến độ dự án |

## 9. Làm việc nhóm trên GitHub

1. Clone một lần theo mục 4. Trước khi nhận việc mới, chạy `git status` và lưu thay đổi đang làm trên nhánh của mình. Cập nhật `main` và tạo nhánh riêng. Ví dụ cho công việc khám phá dữ liệu:

   ```bash
   git switch main
   git pull --ff-only origin main
   git switch -c feature/eda
   ```

2. Sửa mã hoặc notebook, chạy kiểm tra liên quan, rồi xem thay đổi. Ví dụ khi bạn đã lưu notebook `notebooks/01_eda.ipynb`:

   ```bash
   git status --short
   git diff
   git add -- notebooks/01_eda.ipynb
   git diff --cached
   git commit -m "Thêm notebook khám phá dữ liệu"
   git push -u origin feature/eda
   ```

3. Trên GitHub, chọn **Compare & pull request**, đặt nhánh đích là `main` và nhánh nguồn là nhánh của bạn. Mô tả thay đổi, ghi cách kiểm tra, rồi nhờ một thành viên duyệt. Commit và push tiếp trên cùng nhánh để cập nhật Pull Request. Không tự ý push trực tiếp lên `main`.
4. Nếu Pull Request có xung đột, cập nhật nhánh của mình từ `origin/main`:

   ```bash
   git switch feature/eda
   git fetch origin
   git merge origin/main
   ```

   Dùng **Merge Editor** trong VS Code hoặc bàn với người sửa cùng tệp để chọn nội dung cuối cùng. Chạy lại kiểm tra, dùng `git add --` kèm đường dẫn từng tệp đã xử lý, rồi chạy `git merge --continue` và `git push`. Nếu cần quay về trạng thái trước lần merge đang dang dở, dùng `git merge --abort`. Sau khi Pull Request được gộp, chuyển về `main` và chạy `git pull --ff-only origin main`.

## 10. Quy định chung

- Dùng chữ thường, không dấu và dấu gạch dưới cho tên tệp Python và notebook, ví dụ `build_features.py` và `01_eda.ipynb`.
- Đặt tên biến và hàm theo mục đích. Chú thích các giả định quan trọng, đơn vị, cách xử lý thời gian và lý do của những bước khó hiểu. Đưa mã dùng lại từ notebook vào `src/`.
- Lưu môi trường ảo và API key cục bộ. Đặt dữ liệu lớn trong `data/raw/` hoặc `data/processed/`, lưu mô hình và kết quả lớn trong `outputs/`. Kiểm tra danh sách tệp đã stage trước khi commit. Xóa đầu ra notebook có dữ liệu nhạy cảm hoặc kích thước lớn trước khi chia sẻ.

## 11. Lộ trình thực hiện

- [x] **Tuần 1.** Tạo cấu trúc dự án, chuẩn bị môi trường Python 3.11 và kiểm tra CPU, GPU, Jupyter.
- [ ] **Tuần 1.** Ba thành viên tự kiểm tra môi trường trên máy sẽ dùng và thống nhất quy trình GitHub.
- [ ] **Tuần 2.** Dùng bộ dữ liệu đã tải để thực hiện EDA, xử lý mốc thời gian, chia tập theo thời gian và xây dựng mô hình cơ sở.
- [ ] **Tuần 3.** Tạo đặc trưng trễ và đặc trưng lịch, phân cụm K-Means, huấn luyện và đánh giá các mô hình học máy.
- [ ] **Tuần 4.** Thử mô hình học sâu, so sánh với mô hình cơ sở và mô hình học máy trên cùng tập kiểm tra.
- [ ] **Tuần 5.** Hoàn thiện dashboard, tài liệu tái lập kết quả và nội dung trình bày.

## 12. Cập nhật notebook tuần 1

Các số đo ở mục này ghi lại bản tối ưu đầu tiên. Xem mục 13 để chạy và đối chiếu bản nghiệm thu hiện tại.

- Notebook chia nhỏ các ô kiểm tra và trình bày ví dụ đọc số đo, quy đổi kWh, diễn giải thống kê và quy trình dự báo theo giờ.
- Cài thêm tqdm (thư viện hiển thị thanh tiến độ) nếu môi trường ML11 được tạo trước bản cập nhật:

  ```powershell
  python -m pip install tqdm==4.70.1
  ```

- Run All (Chạy tất cả) hiển thị tiến độ, số phần đã đọc và thời gian còn lại ước tính. Notebook dùng bộ đọc số cho tệp sạch và chỉ quét thêm lượt để đếm chính xác các điểm vượt ngưỡng đã tính. Bảng cuối ghi thời gian thực thi thực tế.
- Lần kiểm thử trong VS Code với kernel Python (ML11): 17 ô mã chạy thành công, tổng thời gian trong notebook **41,17 giây**. Lượt kiểm tra đọc 69 phần trong **21,33 giây**, lượt đếm vượt ngưỡng đọc 69 phần trong **14,55 giây**.

## 13. Nghiệm thu bốn đầu việc tuần 1

| Đầu việc | Sản phẩm và cách kiểm tra |
| --- | --- |
| Phát biểu bài toán | [Notebook tổng quan](notebooks/01_data_overview.ipynb) và [báo cáo Word](docs/Bao_cao_tuan_1_ML11.docx). |
| Dữ liệu đã tải | 710.998.915 byte (678,06 MiB), 140.256 dòng × 371 cột. Chạy `python scripts/download_data.py` để kiểm tra tệp hiện có hoặc tải nếu chưa có. |
| Từ điển dữ liệu | [Danh mục đầy đủ 371 cột](docs/data_dictionary.md). |
| Kho Git | [Kho ML11 trên GitHub](https://github.com/hai12354/ML11-Electricity-Forecasting). Tệp gốc để cục bộ tại `data/raw/LD2011_2014.txt`. |

Kiểm tra toàn tệp không phát hiện ô thiếu, sai kiểu, giá trị âm hoặc vô hạn, dòng hoặc mốc trùng, hay gián đoạn trên lưới 15 phút. Có **10.457.342 ô bằng 0 (20,1511%)**; cả 370 chuỗi đều có số đo khác 0. Có **150.755 điểm vượt ngưỡng sàng lọc ở 312 chuỗi**; đây là ứng viên kiểm tra, có thể gồm các đỉnh tải thật. Tuần 1 chưa thực hiện tiền xử lý chính thức, chia tập hoặc huấn luyện.

Bản nghiệm thu chạy đủ **21 ô mã** bằng kernel Python (ML11) trong **22,45 giây** tính trong notebook. Đỉnh bộ nhớ thường trú của tiến trình kernel đo được là **582,09 MiB**. Bản này đọc tệp gốc một lượt, dùng vùng lưu tạm để tính tứ phân vị chính xác và đếm điểm vượt ngưỡng theo từng khách hàng. Cài thư viện theo `requirements.txt` rồi mở project trong VS Code, chọn **Python (ML11)** và bấm **Run All**. Kết quả đo ở mục 12 thuộc bản trước.

## 14. Changelog (Lịch sử cập nhật)

### 2026-12-11 — Bàn giao tuần 1

- Rà soát hướng dẫn tái lập: chọn trình thông dịch và kernel trong VS Code, vị trí tệp dữ liệu cục bộ, dung lượng tạm và nhánh chứa sản phẩm.
- Ghi nhận kết quả kiểm tra chất lượng cùng các sản phẩm đã nghiệm thu ở mục 13. Báo cáo Word đã mở thử trong Microsoft Word và phân trang thành hai trang A4.


## 15. Notebook phân tích dữ liệu tuần 1

Bản hiện tại của [Notebook tổng quan](notebooks/01_data_overview.ipynb) bổ sung thống kê mô tả cho 370 điểm đo, kiểm tra dữ liệu theo từng cột, phân tích tải theo lịch, so sánh các chuỗi trên cùng cửa sổ năm 2014 và phân tích tương quan Pearson của 10 chuỗi đại diện. Mục 12–14 lưu kết quả của các bản trước.

- Tệp gốc có 140.256 dòng và 371 cột. Có **10.457.342 số 0 (20,1511%)**, gồm 9.958.262 trước, 418.128 trong và 80.952 sau khoảng giữa hai số đo khác 0. Không phát hiện ô thiếu, dòng trùng hay mốc thiếu trên lưới 15 phút.
- Phương pháp khoảng tứ phân vị (IQR) đánh dấu **1.000.549 số đo ở 256 chuỗi** bằng ngưỡng 1,5 × IQR. Con số ở mục 13 là kết quả của tiêu chí sàng lọc trước đây.
- So sánh theo cùng cửa sổ năm 2014 có 348 điểm đo đủ điều kiện. Trong nhóm cố định 157 điểm đo, giờ 17:00 có tổng tải trung bình cao nhất (137.858,41 kW), giờ 03:00 thấp nhất (64.329,41 kW). Cách gán theo ngày bắt đầu khoảng dựa trên giả định nhãn cuối khoảng.
- Chạy toàn bộ bằng Python 3.11.18 trong môi trường Conda `ml11`. Lần kiểm thử đã lưu **26 ô mã, 32 bảng và 15 hình** trong 66,47 giây trong Notebook, gồm 40,71 giây đọc và 8,24 giây tổng hợp. Tệp gốc được đọc một lượt theo từng phần. Thư mục tạm của hệ điều hành cần khoảng 395,93 MiB trống cho phân vị chính xác.
- Tuần 2 ưu tiên xác nhận nhãn giờ và giờ mùa hè, kiểm tra các đoạn 0 và đỉnh, xác minh tổng hợp theo giờ và chốt cách chia theo thời gian. Chi tiết ở [từ điển dữ liệu](docs/data_dictionary.md) và [báo cáo tuần 1](docs/Bao_cao_tuan_1_ML11.docx).
