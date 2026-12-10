# ML11-Electricity-Forecasting

Dự báo phụ tải điện 24 giờ tới cho hàng trăm khách hàng

Tuần 1 thiết lập môi trường Python 3.11, Jupyter và quy trình cộng tác cho nhóm ba người. Bài kiểm tra dùng 48 giá trị phụ tải tổng hợp và một phép nhân ma trận. Dữ liệu khách hàng và việc huấn luyện mô hình thuộc các giai đoạn sau.

## Máy chính · Windows x64, Conda và RTX 3060

Trên máy chính, mở **Anaconda Prompt** và chạy các lệnh sau để dùng môi trường đã thiết lập.

```bat
cd /d D:\ML11-Electricity-Forecasting
conda activate ml11
python -m pip check
python scripts/check_environment.py --device cuda
python -m jupyterlab
```

Trong JupyterLab, chọn kernel **Python (ML11 GPU)**. Để dựng lại trên một máy Windows x64 có driver NVIDIA tương thích, mở Anaconda Prompt tại thư mục chứa `environment.yml` và chạy các lệnh dưới đây. Chỉ chạy lệnh tạo khi tên `ml11` còn trống. Có thể kiểm tra bằng `conda env list`.

```bat
conda env create -f environment.yml
conda activate ml11
python -m ipykernel install --user --name ml11 --display-name "Python (ML11 GPU)"
python scripts/check_environment.py --device cuda
```

`environment.yml` cài Python 3.11, đọc các phiên bản thư viện trong `requirements.txt` và chọn wheel PyTorch 2.6.0 có CUDA 12.4. Cấu hình này đã chạy phép nhân tensor trên RTX 3060 12 GB với driver 610.88. Có thể xem driver hiện tại bằng `nvidia-smi`. [Các bản cài đặt chính thức của PyTorch](https://pytorch.org/get-started/previous-versions/#v260)

## Hai máy thành viên · Windows x64, venv và CPU

Mỗi thành viên chỉ cần Git và CPython 3.11 64-bit. Trong PowerShell, chuyển vào thư mục dự án rồi chạy các lệnh sau. Nếu máy dùng lệnh `python` thay cho `py`, kiểm tra `python --version` trả về 3.11.x rồi tạo môi trường bằng `python -m venv .venv`.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install "torch==2.6.0+cpu" --index-url https://download.pytorch.org/whl/cpu
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe scripts/check_environment.py --device cpu
.\.venv\Scripts\python.exe -m ipykernel install --user --name ml11-cpu --display-name "Python (ML11 CPU)"
.\.venv\Scripts\python.exe -m jupyterlab
```

Các lệnh gọi thẳng Python trong `.venv`, kể cả khi PowerShell hạn chế chạy script kích hoạt. Trong JupyterLab, chọn **Python (ML11 CPU)**. Để kiểm tra notebook dùng đúng môi trường, chạy ô sau.

```python
import sys
import torch

print(sys.executable)
print(torch.__version__, torch.version.cuda)
```

Máy CPU sẽ hiển thị đường dẫn trong `.venv`, phiên bản Torch có hậu tố `+cpu` và giá trị CUDA `None`. Máy chính sẽ hiển thị Python trong `envs\ml11`, hậu tố `+cu124` và CUDA `12.4`.

Khi bài kiểm tra môi trường thành công, dòng cuối ghi thiết bị đã dùng, kích thước hai ma trận `256x128 @ 128x64` và `sum=12580231`. Bài kiểm tra so sánh từng phần tử với kết quả NumPy. Chế độ `--device cuda` báo lỗi nếu PyTorch không dùng được GPU.

## Thư mục làm việc

| Đường dẫn | Nội dung |
| --- | --- |
| `data/raw/` | Bản gốc của dữ liệu phụ tải, lưu cục bộ |
| `data/processed/` | Dữ liệu sau xử lý, lưu cục bộ |
| `notebooks/` | Notebook của nhóm |
| `src/` | Mã Python dùng chung |
| `scripts/check_environment.py` | Đọc/ghi Parquet trong bộ nhớ, kiểm tra thống kê, vẽ biểu đồ và đối chiếu phép nhân tensor với NumPy |
| `outputs/` | Biểu đồ và kết quả sinh ra trên từng máy |

`.gitignore` bỏ qua dữ liệu và kết quả trong ba thư mục lưu cục bộ, môi trường `.venv` và checkpoint của Jupyter. Các tệp `.gitkeep` giúp giữ cấu trúc thư mục khi clone kho.

## Làm việc nhóm qua GitHub

1. Khi lấy dự án lần đầu, chạy `git clone https://github.com/hai12354/ML11-Electricity-Forecasting.git`, rồi `cd ML11-Electricity-Forecasting`. Mỗi người chọn một đầu việc và một nhánh riêng. Ví dụ dưới đây minh họa một thay đổi tài liệu.
2. Kiểm tra `git status`, lưu phần đang làm trên nhánh của mình, rồi bắt đầu nhánh mới từ `main` đã đồng bộ.

   ```bash
   git switch main
   git pull --ff-only origin main
   git switch -c docs/huong-dan-du-lieu
   ```

3. Sau khi sửa README, kiểm tra thay đổi rồi chỉ stage tệp liên quan. Với thay đổi môi trường, chạy lại `pip check` bằng Python của dự án và bài kiểm tra CPU hoặc CUDA ở trên.

   ```bash
   git diff
   git add -- README.md
   git diff --cached
   git commit -m "Bổ sung hướng dẫn thư mục dữ liệu"
   ```

4. Khi đã kiểm tra nội dung commit và sẵn sàng chia sẻ, chạy `git push -u origin docs/huong-dan-du-lieu`. Trên GitHub, mở **Compare & pull request**, chọn nhánh đích `main`, mô tả thay đổi và ghi kết quả kiểm thử. Mời một thành viên khác review.
5. Nếu cần chỉnh theo góp ý, commit và push lên cùng nhánh để cập nhật Pull Request. Sau khi nhóm duyệt và merge, mỗi thành viên chạy `git switch main` và `git pull --ff-only origin main` trước khi bắt đầu việc tiếp theo.
