[![TAH · Electricity Forecasting · Time series](https://raw.githubusercontent.com/trananhhai2006/trananhhai2006/main/assets/banners/ML11-Electricity-Forecasting-v3.svg)](https://github.com/trananhhai2006)

## Electricity Forecasting · Evaluated

Predict hourly demand for the next 24 hours. **370 customers · 46.14 kW test MAE.**

### Problem and objective

How much power should be reserved at midnight for each of the next 24 hours?

| Project overview | Implementation |
| --- | --- |
| Dataset and inputs | UCI ElectricityLoadDiagrams20112014 · 370 customers. The final replay covers November and December 2014. |
| Method and architecture | Generate features available at forecast time → compare baselines and boosted models → evaluate rolling windows → replay forecasts in Streamlit. |
| Technology stack | HistGradientBoosting · Streamlit |
| Repository structure | [app](app) · [results/metrics](results/metrics) · [docs](docs) |

### Installation and usage

Install `requirements.txt` with pip in the environment from §2. With the saved results present, run `python run_all.py app`.

### Experimental results, limitations and next steps

Hist31 reached 46.14 kW MAE. The nominal 80% interval covered 77.19% of readings. Recalibrate intervals on a separate time window before testing on live data.

**Author and project context** · [Tran Anh Hai](https://github.com/trananhhai2006) · Time series. See the original Vietnamese documentation below for scope and credits.

---

# ML11 · Dự báo phụ tải điện 24 giờ tới cho 370 khách hàng

| Tổng quan | Electricity Forecasting |
| --- | --- |
| Kiến trúc | Mỗi ngày, hệ thống tạo dự báo theo giờ cho 370 khách hàng trong 24 giờ tới. Mục 4–5 trình bày cách tạo đặc trưng và ngăn rò rỉ dữ liệu. |
| Kết quả thực nghiệm | Hist31 đạt MAE **46,14 kW** trên tập kiểm tra. Khoảng dự báo mục tiêu 80% bao phủ **77,19%** số đo. |
| Bắt đầu | Dùng mục 1 để phát lại dữ liệu lịch sử trên Streamlit hoặc mục 2 để thiết lập môi trường cục bộ. |

**Lúc 00:00, cần dự trù bao nhiêu công suất cho từng giờ trong ngày?** ML11 dùng lịch sử công suất và lịch Bồ Đào Nha để trả về 24 dự báo theo giờ, mỗi dự báo có cận dưới và cận trên. Người điều độ có thể xem giờ dự kiến đạt đỉnh, ước tính điện năng cả ngày và nhận biết khi nào cần xem xét thêm phương án dự phòng.

[Học trong 7 ngày](docs/00_BAT_DAU_TU_DAY.md) · [Báo cáo PDF](reports/final/Bao_cao.pdf) · [Slide thuyết trình](reports/final/Thuyet_trinh.pptx) · [130 câu vấn đáp](reports/VAN_DAP.md) · [Bằng chứng kiểm thử](results/experiments/pytest.txt)

> **Trạng thái** · Đã hoàn tất thực nghiệm trên bộ xử lý trung tâm (CPU) và kiểm toán bản tham chiếu. Hist31 đạt **MAE (sai số tuyệt đối trung bình) 46,14 kW**, giảm **11,05%** so với lặp lại hôm qua. Khoảng dự báo đặt mục tiêu 80% nhưng chỉ bao phủ **77,19%** số đo. Ứng dụng phát lại tháng 11–12/2014, chưa kết nối công tơ trực tiếp.

![Trang Dự báo 24 giờ hiển thị công suất thực tế, đường dự báo và các giờ nằm ngoài khoảng của MT_362](reports/ui_preview/05_1440x900.png)

*Ngày 25/12/2014 tại MT_362, 12 trong 24 số đo nằm ngoài khoảng. Các chấm đỏ cho biết giờ cần kiểm tra. Đây là kết quả của một điểm đo.*

<a id="muc-luc"></a>

## Mục lục

1. [Mở ứng dụng và chạy thử](#mo-ung-dung)
2. [Cài đặt sau khi lấy mã từ GitHub](#cai-dat)
3. [Dữ liệu và bài toán nghiệp vụ](#du-lieu)
4. [Quy trình dự báo và kiểm soát rò rỉ](#quy-trinh)
5. [Đặc trưng, phân cụm và mô hình](#phuong-phap)
6. [Kết quả và cách đọc chỉ số](#ket-qua)
7. [Độ ổn định, khoảng dự báo và ngày lễ](#rui-ro)
8. [Cấu trúc dự án và tài liệu học tập](#tai-lieu)
9. [Tối ưu dự án và kiểm thử](#toi-uu)
10. [Tiến độ và hướng phát triển](#tien-do)

<a id="mo-ung-dung"></a>

## 1. Mở ứng dụng và chạy thử

Nếu máy đã có môi trường `ml11` và bộ kết quả, mở PowerShell có Conda và chạy từ thư mục dự án.

```powershell
Set-Location D:\ML11-Electricity-Forecasting
conda activate ml11
python run_all.py app
```

Mở địa chỉ Streamlit in ra, thường là `http://127.0.0.1:8501`. Dừng máy chủ bằng `Ctrl+C`. [Trình chạy](run_all.py) tự nhận thư viện bổ sung trong `.packages` nếu có. Đổi trang, bộ lọc hay mô hình chỉ đọc dữ liệu đã lưu.

**Kịch bản trình diễn trong ba phút**

1. Ở [Tổng quan](reports/ui_preview/01_1440x900.png), xem MAE và độ bao phủ. Mở [Phân tích dữ liệu](reports/ui_preview/02_1440x900.png) để nhận diện nhịp ngày, tuần và các giờ tải cao.
2. Mở [Phân cụm khách hàng](reports/ui_preview/03_1440x900.png) rồi [So sánh mô hình](reports/ui_preview/04_1440x900.png). Giải thích vì sao chọn Hist31 dù Hist15 đứng đầu về MAE trong kỳ cuối.
3. Ở [Dự báo 24 giờ](reports/ui_preview/05_1440x900.png), chọn **MT_362 → 25/12/2014 → Hist31 → Xem dự báo**. Đổi sang 11/12/2014, cũng là thứ Năm, để so sánh. Tải [CSV mẫu 24 giờ](reports/ui_preview/forecast.csv) và kiểm tra cờ ngoài khoảng.
4. Mở [Đánh giá và phân tích lỗi](reports/ui_preview/06_1440x900.png) → [Giáng sinh](reports/ui_preview/christmas.png) để chuyển từ một điểm đo sang toàn bộ 370 điểm. [Giới thiệu và tiến độ](reports/ui_preview/07_1440x900.png) tập hợp tài liệu và giới hạn sử dụng.

<a id="cai-dat"></a>

## 2. Cài đặt sau khi lấy mã từ GitHub

### Chuẩn bị môi trường

Hướng dẫn áp dụng cho **nhánh đã chứa bản nâng cấp này**. Trước khi các thay đổi cục bộ được đẩy lên GitHub, kho từ xa có thể còn thiếu mã và báo cáo. Kiểm tra có `run_all.py` và `app/main.py` sau khi sao chép kho. Nếu đã có bản làm việc đầy đủ, dùng [mục 1](#mo-ung-dung).

```powershell
git clone https://github.com/trananhhai2006/ML11-Electricity-Forecasting.git
Set-Location ML11-Electricity-Forecasting
conda create -n ml11 python=3.11 pip -y
conda activate ml11
python -m pip install -r requirements.txt
python run_all.py check
```

[requirements.txt](requirements.txt) phục vụ bản CPU. Nếu cần nhánh PyTorch trên Windows x64, có thể tạo môi trường bằng `conda env create -f environment.yml` thay cho bước tạo và cài bằng pip ở trên. [environment.yml](environment.yml) chọn PyTorch 2.6.0 cu124. Lệnh `check` liệt kê phiên bản, chưa kiểm tra thực thi GPU. Máy thực nghiệm dùng Python 3.11.18 và một số thư viện cục bộ. Chưa kiểm chứng cài mới trong môi trường trống.

### Chọn cách khôi phục dữ liệu

[Quy tắc Git](.gitignore) giữ dữ liệu, trọng số và mảng dự báo lớn trên máy. Trong [38 tệp tham chiếu](reports/audit_v2/protected.json), **26 tệp** có thể đưa vào Git, gồm bản khóa và 25 bảng chỉ số. **12 tệp** bị loại khỏi Git gồm hai tệp dữ liệu, tám tệp trong `models/` và hai tệp trong `results/predictions/`. Danh mục SHA-256 dùng để xác minh nội dung, không chứa dữ liệu để giải nén.

**Cách A · Mở đúng bản trình diễn, không huấn luyện**

Với các bảng, tài liệu và mã đã có trong bản sao đầy đủ, nhận hai tệp sau từ người giữ bản thực nghiệm và đặt đúng đường dẫn tương đối. Kho chưa cung cấp liên kết tải công khai cho các tệp này.

- `data/processed/hourly.parquet` chứa số đo theo giờ cho trang phân tích.
- `results/predictions/test.npz` chứa giá trị thực, dự báo, bán kính khoảng và định danh để phát lại kỳ kiểm tra.

Kiểm tra hai tệp bằng PowerShell trước khi mở ứng dụng.

```powershell
$ref = Get-Content -Raw reports/audit_v2/protected.json | ConvertFrom-Json
foreach ($path in 'data/processed/hourly.parquet','results/predictions/test.npz') {
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) { throw "Thiếu $path" }
    if ((Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash -ne $ref.$path) {
        throw "Sai SHA-256 của $path"
    }
}
python run_all.py app
```

Muốn kiểm toán toàn bộ, khôi phục đủ các tệp trong danh mục theo đúng đường dẫn và chạy `python -m scripts.audit_v2 --check` trong môi trường đủ thư viện. Giữ nguyên cả ký tự xuống dòng của CSV và JSON khi chuyển máy. Nếu sai dấu, đối chiếu bản lưu gốc trước khi sử dụng. Chỉ nạp trọng số từ nguồn tin cậy.

<details>
<summary><strong>Cách B · Tái tạo từ UCI khi không có kho dự báo (có huấn luyện)</strong></summary>

Lệnh `python scripts/download_data.py` [tải và kiểm tra dữ liệu](scripts/download_data.py), tự dùng lại tệp hợp lệ. Nếu tải thủ công, giải nén `LD2011_2014.txt` từ [UCI](https://archive.ics.uci.edu/dataset/321/electricityloaddiagrams20112014) vào `data/raw/`. Riêng dữ liệu gốc chưa đủ để phát lại dự báo.

Chỉ dùng các lệnh dưới đây trong một bản sao nghiên cứu riêng chưa có mô hình hay dự báo. Giữ nguyên bản tham chiếu vì quy trình ghi các bảng và thông số mới. Hai lệnh `Rename-Item` giữ các kết quả đã xuất bản dưới tên riêng trong bản sao này.

```powershell
python scripts/download_data.py
if ($LASTEXITCODE -ne 0) { throw "Kiểm tra lại dữ liệu UCI" }
if ((Test-Path models) -or (Test-Path results/predictions) -or (Test-Path results-published)) {
    throw "Hãy dùng một bản sao mới, chưa có kết quả cục bộ"
}
Rename-Item -LiteralPath results -NewName results-published
python -m src.train
if ($LASTEXITCODE -ne 0) { throw "Lỗi huấn luyện" }
python -m src.eda
if ($LASTEXITCODE -ne 0) { throw "Lỗi phân tích dữ liệu" }
python -m src.review
if ($LASTEXITCODE -ne 0) { throw "Lỗi đánh giá cuốn chiếu" }
```

[Lệnh huấn luyện](src/train.py) tổng hợp dữ liệu, học mô hình và ghi dự báo. Hai lệnh sau tạo bảng khám phá và bổ sung đánh giá cuốn chiếu. Trước khi dùng trang phân tích lỗi, cần dựng lại ba bảng Giáng sinh từ dự báo mới để tránh trộn hai lần chạy. Trong cùng bản sao nghiên cứu, giữ nguyên bộ kiểm toán đã xuất bản và tạo bộ mới.

```powershell
if ((Test-Path reports/audit_v2_published) -or -not (Test-Path results/predictions/test.npz)) {
    throw "Kiểm tra lại bản sao nghiên cứu và kết quả dự báo"
}
Rename-Item -LiteralPath reports/audit_v2 -NewName audit_v2_published
python -m scripts.audit_v2
if ($LASTEXITCODE -ne 0) { throw "Kiểm tra lại cấu hình, mô hình thắng và các bảng chỉ số" }
python -m scripts.case_study
python run_all.py app
```

Bản kiểm toán mới có dấu riêng. Đối chiếu với bản đã xuất bản trước khi trích số liệu. Mã phân tích ngày lễ và kiểm định hiện giả định Hist31 thắng. Nếu bản mới chọn mô hình khác, cần điều chỉnh phần phân tích trong bản nghiên cứu trước khi dùng. Nhật ký thời gian, phần cứng và thư viện có thể làm thay đổi dấu tệp. Các báo cáo đã xuất bản vẫn mô tả lần chạy gốc. Xem [hướng dẫn tái lập](REPRODUCIBILITY.md) về phông chữ, thư viện và điều kiện chạy.

</details>

<a id="du-lieu"></a>

## 3. Dữ liệu và bài toán nghiệp vụ

**Phụ tải** là công suất mà khách hàng cần tại một thời điểm hoặc bình quân trong một khoảng. Đơn vị kW đo công suất, còn kWh đo điện năng tích lũy. Dự báo thấp có thể khiến đơn vị vận hành thiếu nguồn dự phòng. Dự báo cao có thể làm tăng lượng điện đặt mua. Muốn quy sai số thành tiền cần biết giá và chi phí mất cân bằng.

Đây là **Time Series Forecasting (dự báo chuỗi thời gian)** với đầu ra hồi quy. Tại mỗi lần phát hành, hệ thống ước tính 24 giá trị liên tục cho từng khách hàng. Ví dụ, nếu bình quân dự báo trong ngày là 20 kW thì điện năng dự kiến là 480 kWh. Lịch 24 giờ còn cho biết thời điểm cần công suất lớn nhất, điều mà tổng điện năng không thể hiện.

**Nguồn** · Artur Trindade, [ElectricityLoadDiagrams20112014](https://doi.org/10.24432/C58C86), UCI Machine Learning Repository, giấy phép CC BY 4.0. Dự án tổng hợp từ 15 phút thành giờ và xây dựng đặc trưng từ dữ liệu gốc.

- **140.256 dòng × 371 cột** gồm thời gian và 370 điểm đo ẩn danh. Tệp bắt đầu lúc 00:15 ngày 01/01/2011 và kết thúc lúc 00:00 ngày 01/01/2015. [Kiểm toán dữ liệu](results/experiments/audit.json) ghi nhận lưới liên tục, không có mốc trùng.
- **35.064 giờ** sau tổng hợp. Dựa trên hai biên tệp, dự án coi nhãn là cuối khoảng. Bốn mẫu kết thúc lúc 00:15, 00:30, 00:45 và 01:00 thuộc giờ bắt đầu lúc 00:00.
- **10.457.342 số 0**, chiếm 20,15% số ô công suất. Trong đó, 9.958.262 ô nằm trước lần ghi dương đầu tiên. Xóa toàn bộ số 0 sẽ làm mất cả 499.080 ô sau thời điểm bắt đầu và có thể đẩy trung bình lên cao.
- **Giờ mùa hè** · UCI duy trì 96 mẫu mỗi ngày, mô tả việc điền 0 khi đổi giờ tháng 3 và gộp số đo vào tháng 10. Dự án giữ lưới đã công bố và không suy diễn lại hai giờ riêng từ một số đo đã gộp. Xem [thẻ dữ liệu](DATA_CARD.md) và [từ điển 371 cột](docs/data_dictionary.md).

Với bốn công suất trung bình $P_1,\ldots,P_4$ trong các khoảng dài 0,25 giờ, công suất giờ và điện năng giờ được tính như sau.

$$
\bar P=\frac{1}{4}\sum_{j=1}^{4}P_j,\qquad E=\sum_{j=1}^{4}P_j\times 0.25\,\mathrm{h}
$$

Bốn mẫu 8, 12, 16 và 20 kW cho **14 kW bình quân** và **14 kWh trong giờ đó**. [Mã tiền xử lý](src/data.py) đọc theo khối, kiểm tra lưới và đối chiếu điện năng từng khách hàng trước và sau tổng hợp. Đổi sang giờ làm mất chi tiết của các đỉnh ngắn.

<a id="quy-trinh"></a>

## 4. Quy trình dự báo và kiểm soát rò rỉ

```mermaid
flowchart TD
    A["UCI · 370 điểm đo mỗi 15 phút"] --> B["Kiểm tra lưới, số 0 và điện năng"]
    B --> C["Tổng hợp theo giờ và chia theo thời gian"]
    C --> D["Phân tích chu kỳ và xây hồ sơ quá khứ"]
    D --> E["Đặc trưng trễ, lịch, cửa sổ và K-Means"]
    E --> F["Mốc cơ sở, Ridge, cây tăng cường và MLP"]
    F --> G["Xác thực và chọn theo MAE"]
    F --> H["Kiểm tra cuốn chiếu và loại bỏ nhóm biến"]
    G --> I["Hiệu chỉnh khoảng và khóa cấu hình"]
    I --> J["Kiểm tra độc lập trên 61 ngày"]
    J --> K["Phân tích sai số và ứng dụng Streamlit"]
    H --> K
```

**Data Leakage (rò rỉ dữ liệu)** xảy ra khi mô hình sử dụng thông tin chưa có lúc phát hành. Chia ngẫu nhiên có thể đưa ngày tháng 12 vào phần học để dự báo tháng 7. ML11 chia theo thời gian và dành riêng một giai đoạn để ước lượng độ bất định.

| Giai đoạn | Phạm vi, gồm hai ngày biên | Vai trò |
|---|---|---|
| Hồ sơ ban đầu | 01/01/2011 – 31/03/2014 | Tạo hồ sơ 24 giờ, chuẩn hóa và phân cụm |
| Train (huấn luyện) | 01/04 – 30/06/2014 | Học quan hệ giữa lịch sử và tải của ngày đích |
| Validation (xác thực) | 01/07 – 31/08/2014 | Chọn cấu hình có MAE gộp thấp nhất |
| Calibration (hiệu chỉnh) | 01/09 – 31/10/2014 | Ước lượng bán kính cho từng điểm và từng giờ |
| Test (kiểm tra cuối) | 01/11 – 31/12/2014 | Đánh giá sau khi khóa, không dùng để tinh chỉnh |

**Cách đọc một dự báo** · Khi phát hành lúc 00:00 ngày 25/12, tải 15:00 ngày 24/12 đã biết, còn tải 09:00 ngày 25/12 chưa biết. Cả 24 đầu ra dùng chung mốc cắt. Sang ngày 26/12, số đo ngày 25/12 đã trở thành lịch sử hợp lệ. [Bộ kiểm thử](tests/test_ml11.py) thay dữ liệu tương lai để đối chiếu từng bước dự báo.

Sổ 01 khảo sát toàn nguồn nhằm kiểm tra chất lượng. Phần [phân tích khám phá dùng cho mô hình](src/eda.py) chỉ lấy dữ liệu đến hết tháng 6/2014. Cách làm này giới hạn rò rỉ qua biến đầu vào nhưng chưa đủ để tuyên bố nghiên cứu hoàn toàn mù với dữ liệu cuối kỳ.

<a id="phuong-phap"></a>

## 5. Đặc trưng, phân cụm và mô hình

### Vì sao dùng lịch sử hai tuần?

Trước tháng 7/2014, [hệ số tự tương quan của tổng tải](results/metrics/seasonality.csv) đạt **0,9884** ở khoảng cách 24 giờ và **0,9648** ở 168 giờ. Điều này gợi ý so sánh cùng giờ hôm qua và tuần trước. Hệ số cao trên tổng tải chưa bảo đảm từng khách hàng đều có nhịp đều đặn.

[Feature Engineering (kỹ thuật tạo đặc trưng)](src/features.py) tạo **43 biến** cho mỗi cặp điểm đo và giờ dự báo.

- **4 biến trễ** lấy đúng giờ cần dự báo cách 24, 48, 168 và 336 giờ.
- **13 biến lịch** biểu diễn giờ, thứ, tháng, quý, mùa, cuối tuần, ngày lễ và các cặp sin/cos để giữ quan hệ vòng quanh mốc 0 giờ.
- **15 thống kê trượt** gồm trung bình, độ lệch chuẩn, nhỏ nhất, lớn nhất và trung vị trên 24, 48 và 168 giờ kết thúc trước ngày đích.
- **6 biến hồ sơ và 5 cờ cụm** mô tả mức tiêu thụ, biến động, tỷ trọng cao điểm, ngày thường, cuối tuần, hình dạng tại giờ đích và cụm tương ứng.

Tải được chia cho mức nền bình quân 14 ngày gần nhất, có sàn 1 kW. Sau dự báo, hệ thống nhân lại mức nền để trở về kW. Cách này hạn chế chênh lệch quy mô giữa điểm lớn và nhỏ.

### K-Means phân cụm theo hình dạng tiêu thụ

K-Means tìm tâm cụm để giảm tổng khoảng cách bình phương $J=\sum_i\lVert x_i-\mu_{c_i}\rVert^2$, với $x_i$ là hồ sơ 24 giờ đã chuẩn hóa và $\mu_{c_i}$ là tâm của nhóm chứa điểm $i$. PCA (phân tích thành phần chính) dùng để biểu diễn hồ sơ trên hai trục.

Trong [các phương án từ 2 đến 8 cụm](results/metrics/k.csv), **K = 5** có chỉ số tách cụm Silhouette cao nhất (0,4189), Davies–Bouldin thấp nhất (0,6785) và Calinski–Harabasz bằng 169,34. [Năm cụm](results/metrics/centers.csv) có **1, 115, 34, 214 và 5** điểm. Cụm đông nhất đạt đỉnh lúc 17h. MT_093 đứng riêng với đỉnh lúc 14h. Chưa có thông tin để suy ra ngành nghề.

Tổng số điểm có cụm là **369**. MT_178 chỉ ghi dương từ 18/07/2014 nên giữ mã −1 tại mốc tạo hồ sơ. Cả 370 điểm vẫn được đánh giá.

### Mười cấu hình thuộc năm nhóm phương pháp

1. **Naive (giữ giá trị cuối) và Seasonal Naive (lặp theo mùa)** tạo ba mốc so sánh. Naive lặp công suất 23h hôm qua. S24 và S168 lấy cùng giờ của hôm qua hoặc tuần trước, theo công thức $\hat y_t=y_{t-m}$ với $m=24$ hoặc $168$.
2. **ETS (san bằng mũ)** cộng mức nền và thành phần mùa 24 giờ, không có xu hướng. Hai cấu hình cố định tốc độ cập nhật mức ở 0,05 và 0,20, tốc độ cập nhật mùa ở 0,15. Hệ thống chốt cả ngày trước khi cập nhật bằng số đo thật.
3. **Ridge Regression (hồi quy tuyến tính phạt L2)** tối thiểu hóa $\lVert y-X\beta\rVert^2+\alpha\lVert\beta\rVert^2$. Ma trận $X$ chứa các biến đã chuẩn hóa, $\beta$ là hệ số và $\alpha$ điều khiển mức phạt. So sánh 1 với 100.
4. **HistGradientBoosting (cây tăng cường theo biểu đồ tần suất)** cộng dần cây để sửa sai số, có thể học tương tác giữa giờ và loại ngày. Hist15 và Hist31 lần lượt giới hạn 15 và 31 lá mỗi cây, cùng 60 vòng và tốc độ học 0,1.
5. **MLP (mạng nơ-ron truyền thẳng nhiều lớp)** nhận 336 giá trị của 14 ngày, qua hai lớp 128 và 64 nút rồi trả 24 dự báo. Bản CPU dùng scikit-learn, lô 512, tốc độ học ban đầu 0,001 và giữ trạng thái có lỗi xác thực thấp nhất.

Để giới hạn bộ nhớ, Ridge và cây dùng 31 ngày lấy cách ba ngày trong quý II, còn MLP dùng đủ 91 ngày. Vì cách lấy mẫu khác nhau, chênh lệch quan sát được phản ánh cả thiết kế thí nghiệm. [Mã mạng](src/neural.py) còn có MLP PyTorch và GRU (mạng hồi tiếp có cổng). Cả hai nhánh này chưa có kết quả do Windows chặn nạp PyTorch trên máy thực nghiệm.

<a id="ket-qua"></a>

## 6. Kết quả và cách đọc chỉ số

Mỗi cấu hình có **61 ngày × 370 điểm × 24 giờ = 541.680 dự báo** trong kỳ kiểm tra. [Quy tắc đã khóa](results/experiments/lock.json) chọn MAE gộp nhỏ nhất trên [kỳ xác thực](results/metrics/validation.csv). Các cột còn lại lấy từ [kỳ kiểm tra cuối](results/metrics/test.csv). MAE và RMSE có đơn vị kW.

| Cấu hình | MAE xác thực | MAE kiểm tra | RMSE | MASE | WAPE |
|---|---:|---:|---:|---:|---:|
| **Hist31 · đã chọn** | **53,37** | **46,14** | **362,07** | **0,910** | **8,57%** |
| Hist15 | 53,87 | 45,78 | 376,99 | 0,911 | 8,51% |
| S24 | 55,06 | 51,87 | 388,09 | 1,073 | 9,64% |
| ETS 0,05 | 57,65 | 51,72 | 378,64 | 1,030 | 9,61% |
| Ridge100 | 60,09 | 54,53 | 451,48 | 1,023 | 10,13% |
| ETS 0,20 | 63,45 | 55,13 | 401,83 | 1,093 | 10,24% |
| MLP CPU | 70,12 | 57,12 | 396,69 | 1,223 | 10,61% |
| S168 | 71,45 | 54,30 | 511,16 | 1,060 | 10,09% |
| Ridge1 | 215,37 | 538,09 | 2.548,40 | 11,449 | 99,9965% |
| Naive | 310,46 | 177,85 | 1.039,35 | 3,778 | 33,05% |

**Vì sao giữ Hist31?** Hist31 thắng Hist15 khoảng 0,50 kW ở kỳ chọn. Sang kỳ cuối, Hist15 có MAE thấp hơn 0,36 kW, còn Hist31 có RMSE thấp hơn 14,92 kW. Đổi mô hình theo thứ hạng kỳ cuối sẽ làm mất tính độc lập của kỳ này. So với S24, Hist31 giảm trung bình **5,73 kW** sai số tuyệt đối trên mỗi điểm mỗi giờ.

**Thời gian và tài nguyên** · [Lượt thực nghiệm chính](results/experiments/time.json) mất 51,38 giây sau bước chuẩn bị, với đỉnh bộ nhớ tiến trình 531,03 MiB trên máy Intel Core i3-10100F, RAM 8 GB. Riêng Hist31 mất 3,28 giây, MLP CPU mất 9,17 giây. Các số này chưa bao gồm việc dựng sổ và xuất báo cáo.

**Hai trường hợp cần giải thích khi bảo vệ**

- Ridge1 cho khoảng 99,93% đầu ra âm trước bước chặn về 0. Hệ số tháng phải ngoại suy từ tháng 4–6 sang tháng 11–12. Ma trận chuẩn hóa có hạng 40/43 và bộ giải cảnh báo về độ ổn định số. Phép phát lại khớp dữ liệu và bộ chuẩn hóa. Chưa tách riêng được tác động của từng nguyên nhân. [Biên bản Ridge và ETS](reports/audit_v2/RIDGE_ETS.md) giữ nguyên kết quả bất lợi này.
- MLP CPU có MAE cao hơn Hist31 khoảng 10,98 kW. Mạng nhận chuỗi tải đã chuẩn hóa, trong khi cây còn dùng lịch và hồ sơ. Cần so sánh với cùng thông tin đầu vào và nhiều mùa huấn luyện trước khi kết luận về lợi thế của học sâu.

### Công thức và cách diễn giải

Gọi $y_i$ là số đo, $\hat y_i$ là dự báo và $e_i=\hat y_i-y_i$ là sai lệch trên quan sát $i$. Sai lệch dương tương ứng dự báo thừa. Với $N$ quan sát, [mã đánh giá](src/metrics.py) tính các chỉ số sau.

$$
\mathrm{MAE}=\frac{1}{N}\sum_i |e_i|,\qquad
\mathrm{MSE}=\frac{1}{N}\sum_i e_i^2,\qquad
\mathrm{RMSE}=\sqrt{\mathrm{MSE}}
$$

- **MAE (sai số tuyệt đối trung bình)** cho biết độ lệch điển hình theo đơn vị gốc. **MSE (sai số bình phương trung bình)** và **RMSE (căn của MSE)** đặt trọng số lớn hơn vào sai lệch lớn. Riêng MT_362 chiếm 57,04% tổng bình phương sai số của Hist31. Điều này giúp giải thích khoảng cách giữa 46,14 và 362,07 kW.
- **WAPE (sai số tuyệt đối theo tổng quy mô)** bằng $100\sum_i |e_i| / \sum_i |y_i|$. Mức 8,57% nghĩa là cứ 100 đơn vị tải thực cộng dồn có 8,57 đơn vị sai số tuyệt đối. Không thể suy ra độ chính xác 91,43%. Tính riêng từng điểm rồi lấy trung bình cho **10,58%**, vì cách này cho mỗi điểm hợp lệ trọng số ngang nhau.
- **MASE (sai số tuyệt đối chuẩn hóa theo mốc mùa)** lấy trung bình $|e_i|/d_{c(i)}$, với $d_c$ là MAE của phép lặp hôm qua trên lịch sử học đã hoạt động của điểm $c$. Giá trị 0,910 thấp hơn mốc lịch sử 1. Mẫu số bằng 0 được ghi nhận là không xác định. Mỗi chỉ số WAPE và MASE có một điểm không xác định trong kỳ cuối.
- **R² (hệ số xác định)** bằng $1-\sum_i e_i^2/\sum_i(y_i-\bar y)^2$, với $\bar y$ là tải trung bình. R² gộp đạt 0,9789 nhưng chênh lệch quy mô giữa công tơ có thể che khuất sai số ở từng điểm. Xem [kết quả theo nhóm](results/metrics/groups.csv).

**Tự tính thử** · Thực tế 10 và 20 kW, dự báo 12 và 16 kW. Hai sai lệch là +2 và −4 kW. MAE bằng 3 kW, MSE bằng 10 kW², RMSE xấp xỉ 3,16 kW và WAPE bằng 20%. Nếu cả hai thuộc một điểm có $d_c=4$ kW, MASE bằng 0,75.

<a id="rui-ro"></a>

## 7. Độ ổn định, khoảng dự báo và ngày lễ

### Kết quả có lặp lại qua thời gian?

**Walk-forward Validation (đánh giá cuốn chiếu)** mở rộng phần học từ 01/04/2014 và dịch kỳ đánh giá thêm 14 ngày mỗi lượt. Bốn kỳ trải từ 06/05 đến 30/06. [Các cửa sổ](results/metrics/walk.csv) cho thấy bức tranh sau khi tổng hợp [trung bình và độ lệch chuẩn](results/metrics/stability.csv).

| Mô hình | MAE trung bình (kW) | Độ lệch chuẩn mẫu (kW) |
|---|---:|---:|
| Hist31 | 46,23 | 5,47 |
| S24 | 48,26 | 6,16 |
| Ridge100 | 63,45 | 7,18 |
| S168 | 72,64 | 16,78 |
| Naive | 238,68 | 26,88 |

Hist31 giảm khoảng 2,02 kW so với S24 theo số chưa làm tròn, đồng thời dao động ít hơn. Bốn cửa sổ dùng chung một phần lịch sử và chưa bao phủ mùa đông. [Đối chiếu Hist31](src/review.py) được bổ sung sau khi chọn mô hình.

**Ablation Study (thử loại bỏ nhóm đặc trưng)** · Với cùng Ridge100, MAE xác thực lần lượt là **54,82 → 58,38 → 57,99 → 62,58 → 60,09 kW** khi dùng biến trễ, rồi thêm lịch, thống kê trượt, hồ sơ và nhãn cụm. Nhãn cụm giúp giảm 2,48 kW so với bộ có hồ sơ, nhưng cấu hình chỉ dùng trễ vẫn dẫn đầu. Các biến tương quan có thể làm thay đổi cách Ridge phân bổ hệ số. [Thử nghiệm này](results/metrics/ablation.csv) chưa đo riêng lợi ích của phân cụm trên Hist31.

**Wilcoxon (kiểm định thứ hạng có dấu)** · Ghép MAE hai mô hình trên từng khách hàng. Giả thuyết gốc là phân phối chênh lệch đối xứng quanh 0, đối thuyết hai phía là có dịch chuyển. Với mức ý nghĩa 5% và hiệu chỉnh Bonferroni cho 9 so sánh, Hist31 thắng S24 ở **326/370** điểm, trung vị chênh lệch −1,30 kW, giá trị p hiệu chỉnh khoảng $2,50\times10^{-38}$. Với Hist15, p hiệu chỉnh bằng 0,219 nên chưa đủ bằng chứng về khác biệt. [Kết quả kiểm định](results/metrics/wilcoxon.csv) cần được đọc cùng độ lớn sai số và khả năng các điểm chịu chung ảnh hưởng lịch.

### Khoảng 80% có đáng tin vào ngày lễ?

Với mỗi điểm và mỗi giờ, lấy $q$ là sai số tuyệt đối nhỏ thứ $\lceil0.8(61+1)\rceil=50$ trong 61 ngày hiệu chỉnh. Khoảng dự báo kiểu **Conformal Prediction (dự báo hiệu chỉnh bằng sai số quan sát)** có cận dưới $L=\max(0,\hat y-q)$ và cận trên $U=\hat y+q$.

Độ bao phủ là tỷ lệ $L\le y\le U$. Độ rộng là trung bình $U-L$. Hist31 bao phủ **77,19%**, thấp hơn mục tiêu 2,81 điểm phần trăm, với độ rộng **155,89 kW**. Có **22,81%** số đo ngoài khoảng. Riêng các ngày lễ, mức bao phủ chỉ còn **47,96%**. Nhịp hoạt động thay đổi có thể khiến sai số tháng 9–10 không đại diện cho cuối năm.

![Phụ tải thực, dự báo, độ bao phủ theo giờ và các điểm đóng góp nhiều sai số trong ngày Giáng sinh](reports/audit_v2/christmas.png)

**Ngày 25/12/2014** · Tính trên 370 điểm và 24 giờ, tải thực trung bình là **300,98 kW**, dự báo **541,04 kW**. MAE đạt **245,18 kW**, sai lệch trung bình **+240,06 kW** và độ bao phủ **23,10%**. Lúc 11h, MAE lên tới 354,91 kW. Năm điểm đóng góp 43,28% tổng sai số tuyệt đối trong ngày.

MT_279 ghi 0 cả ngày, trong khi tải trung bình ngày trước và sau đều trên 10.000 kW. Cần nhật ký công tơ hoặc lịch hoạt động để phân biệt nghỉ có kế hoạch với sự cố. Xem [24 giờ](reports/audit_v2/christmas_hours.csv), [đóng góp từng điểm](reports/audit_v2/christmas_meters.csv) và [các ngày lân cận](reports/audit_v2/christmas_days.csv).

<a id="tai-lieu"></a>

## 8. Cấu trúc dự án và tài liệu học tập

```text
ML11-Electricity-Forecasting/
├── app/                 Giao diện Streamlit, thành phần dùng chung và CSS
├── .streamlit/          Cấu hình giao diện
├── data/                raw/ và processed/ chứa dữ liệu cục bộ
├── docs/                Hướng dẫn 00–06, từ điển dữ liệu và phân công
├── models/              Trọng số, hồ sơ và khoảng đã lưu trên máy
├── notebooks/           Tám sổ Jupyter có sẵn đầu ra
├── reports/             final/, study/, audit_v2/, ui_preview/, cleanup/ và VAN_DAP.md
├── results/             experiments/, metrics/, figures/ và hai thư mục cục bộ predictions/, smoke/
├── scripts/             Tải dữ liệu, kiểm toán, dựng sổ, báo cáo và kiểm thử giao diện
├── src/                 Xử lý dữ liệu, học mô hình và đánh giá
├── tests/               Kiểm thử thuật toán, ứng dụng và bản tham chiếu
├── outputs/             Nhật ký và tệp tạm cục bộ
├── run_all.py           Điều phối các chế độ chạy
├── requirements.txt     Thư viện Python
└── environment.yml      Môi trường Conda
```

**Đọc lần đầu** · Bắt đầu với [nghiệp vụ](docs/01_TONG_QUAN_DE_TAI.md), theo dõi [quy trình từng bước](docs/02_QUY_TRINH_XU_LY.md), tra [sổ tay thuật toán](docs/06_THUAT_TOAN.md) và tự giải thích [kết quả thực nghiệm](docs/04_PHAN_TICH_KET_QUA.md).

**Tám notebook (sổ Jupyter)** đã có đầu ra. Mở trực tiếp để học theo bốn chặng.

1. [01 · Kiểm toán dữ liệu](notebooks/01_data_overview.ipynb) → [02 · Khám phá và tổng hợp theo giờ](notebooks/02_eda_preprocessing.ipynb).
2. [03 · Đặc trưng và cụm](notebooks/03_features_clusters.ipynb) → [04 · Mốc cơ sở và học máy](notebooks/04_baselines_ml.ipynb).
3. [05 · Học sâu](notebooks/05_deep_learning.ipynb) → [06 · Cuốn chiếu và loại bỏ đặc trưng](notebooks/06_walk_ablation.ipynb).
4. [07 · Khoảng dự báo và đánh giá](notebooks/07_interval_evaluation.ipynb) → [08 · Phân tích lỗi và kết luận](notebooks/08_errors_conclusion.ipynb).

**Dùng khi bảo vệ** · [Hướng dẫn học cá nhân bằng Word](reports/study/HUONG_DAN_HIEU_TOAN_BO_DE_TAI.docx) · [Báo cáo Word](reports/final/Bao_cao.docx) · [Báo cáo Tuần 1](docs/Bao_cao_tuan_1_ML11.docx) · [Mẫu phân công](docs/PHAN_CONG.md).

<details>
<summary>Các lệnh kiểm tra, dựng lại tài liệu và chạy thực nghiệm</summary>

Dùng `python run_all.py` kèm chế độ bên dưới từ thư mục gốc. Ghi rõ chế độ vì mặc định là `resume`.

| Chế độ | Phạm vi |
|---|---|
| `check`, `app` | Kiểm tra phiên bản hoặc mở giao diện |
| `evaluate-only` | Tính lại ba bảng từ dự báo Test, ghi riêng tại `reports/audit_v2/replay/metrics/` |
| `test` | Kiểm tra máy chủ, tài liệu, sổ và pytest. Cần bộ tham chiếu đầy đủ và dữ liệu thử |
| `notebooks` | Dựng và thực thi lại sổ bằng nhân Python `ml11`. Lưu riêng ghi chú cá nhân trước khi chạy |
| `report-only` | Dựng báo cáo, hình, slide và sách học từ các kết quả cùng ảnh đã lưu |
| `smoke` | Chạy thử quy trình rút gọn với 22 điểm, ghi tại `results/smoke/` |
| `full`, `resume` | Chạy quy trình hoặc tiếp tục. Có thể huấn luyện khi thiếu kết quả. Khi có bản bảo vệ và dự báo cuối, kiểm tra dấu trước khi dựng sổ, báo cáo và kiểm thử |

Đăng ký nhân Jupyter bằng `python -m ipykernel install --user --name ml11 --display-name "Python (ML11)"` nếu cần chạy lại. Dùng Times New Roman khi xuất báo cáo. Trên bộ tham chiếu đã có, chỉ cần `app` để trình diễn. Bài thử khôi phục trong `test` có tạo một mạng tạm trên mẫu nhỏ.

</details>

<a id="toi-uu"></a>

## 9. Project Optimization (Tối ưu dự án) và kiểm thử

| Chỉ tiêu | Trước dọn | Sau dọn | Giảm |
|---|---:|---:|---:|
| Dung lượng toàn thư mục | 849,06 MiB | 809,00 MiB | **40,06 MiB · 4,72%** |
| Tệp | 2.685 | 1.926 | 759 |
| Thư mục | 427 | 334 | 93 |
| Dữ liệu gốc và dữ liệu giờ | 695,38 MiB | 695,38 MiB | 0 MiB |

**Phần được giữ lại lớn nhất là dữ liệu**. Hai tệp chiếm khoảng 86% dung lượng sau dọn, cần cho đối chiếu năng lượng và tái lập đúng kết quả. Phần tiết kiệm chủ yếu đến từ bộ nhớ đệm và bản sao dự báo của pytest. Đã nén lại 62 PNG mà vẫn giữ từng điểm ảnh. Xem [báo cáo dọn dẹp](CLEANUP_REPORT.md) và [thống kê từng thư mục](reports/cleanup/folders.csv).

**Dung lượng dự kiến đưa lên GitHub** ở mốc dọn dẹp là **14,07 MiB cho 190 tệp**. Sau khi viết lại README, phép đo trên cùng phạm vi cho **14,10 MiB · 190 tệp**. Phép đo cộng kích thước các tệp mà `git ls-files -co --exclude-standard` liệt kê, gồm cả tệp chưa được Git theo dõi và chưa tính nén hay lịch sử. Con số này giả định toàn bộ tệp hợp lệ sẽ được đưa lên kho.

### Bằng chứng nghiệm thu nội bộ

- **[57/57 PASS (đạt)](results/experiments/pytest.txt)** trong 39,73 giây. Ba cảnh báo gồm một cảnh báo giao diện Altair và hai cảnh báo điều chỉnh cỡ lô trên mẫu thử khôi phục.
- **38/38 tệp giữ nguyên SHA-256** trước và sau dọn. **10/10 cấu hình** tái tạo khớp từng giá trị trên cả 61 ngày khi dùng đúng cỡ lô gốc. [Kết quả đối chiếu](reports/audit_v2/replay.csv) và [mã kiểm toán](scripts/audit_v2.py).
- **[8 sổ và 82 ô mã](results/experiments/books.json)** có 54 bảng, 38 biểu đồ và 92 phần nhận xét ngay sau các đầu ra. [Kiểm thử nội dung](tests/test_audit_v2.py) kiểm tra sáu mục của mỗi nhận xét.
- **[Máy chủ trả HTTP 200](results/experiments/health.txt)**. Bảy trang qua kiểm thử ứng dụng, xuất CSV đủ 24 giờ. [35 lượt Chromium](reports/ui_preview/qa.json) bao phủ 5 kích thước từ 390 × 844 đến 1920 × 1080. [Thư viện ảnh](reports/ui_preview/README.md) lưu ảnh thật trong khung nhìn giả lập.
- **[Sản phẩm bàn giao](results/experiments/artifacts.json)** gồm PDF 26 trang, Word 10 bảng và 22 hình, PowerPoint 15 trang có ghi chú cùng 130 câu hỏi và trả lời. Kiểm tra tự động chưa thay thế việc mở trực tiếp trên máy trình chiếu.

<a id="tien-do"></a>

## 10. Tiến độ và hướng phát triển

Theo [bảng đối chiếu nội bộ](CHECKLIST.md), [Tuần 1](WEEK1_ACCEPTANCE.md) có bằng chứng cho 7/7 nhóm dữ liệu, [Tuần 2](WEEK2_ACCEPTANCE.md) cho 6/6 nhóm mô hình, [Tuần 3](WEEK3_ACCEPTANCE.md) cho 7/8 nhóm thực nghiệm và [Tuần 4](WEEK4_ACCEPTANCE.md) cho 6/8 nhóm bàn giao, gồm nội dung trình bày của tuần 5 trong lộ trình ban đầu. Chưa có đề cương chính thức để quy đổi thành điểm hay xác nhận đủ điều kiện nộp.

- **P0 · Trước khi nộp** — Đối chiếu đề cương, xác nhận thành viên và khai báo AI, kiểm tra mục lục Word, ghi chú PowerPoint và chạy thử trên máy trình bày.
- **P1 · Nghiên cứu tiếp** — Đánh giá hiệu chỉnh riêng ngày lễ, xử lý điểm mới, kiểm tra Ridge với bộ giải ổn định hơn và so sánh GRU khi môi trường cho phép. Dùng kỳ mới độc lập để đánh giá.
- **P2 · Ứng dụng thực tế** — Bổ sung dữ liệu điện và thời tiết mới, đánh giá chân trời 48 giờ hoặc 7 ngày, giám sát sự thay đổi hành vi tiêu thụ trước khi tự động cập nhật mô hình.

[Tiến độ chi tiết](docs/03_BAO_CAO_TIEN_DO.md) · [Lộ trình phát triển](docs/05_HUONG_PHAT_TRIEN.md) · [Thẻ mô hình](MODEL_CARD.md) · [Việc còn mở](NEXT_STEPS.md) · [Về mục lục](#muc-luc)
