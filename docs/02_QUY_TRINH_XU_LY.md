# Theo dấu một dự báo từ công tơ tới màn hình

![Tám chặng từ công tơ đến màn hình](../reports/audit_v2/pipeline.png)

```mermaid
flowchart TD
 A[Dữ liệu gốc] --> B[Kiểm tra dữ liệu] --> C[Khám phá EDA] --> D[Gộp giờ] --> E[Chia theo thời gian]
 E --> F[Đặc trưng] --> G[K-Means]
 E --> H[Mốc cơ sở]
 G --> I[Ridge và cây]
 E --> J[Mạng đa lớp]
 H --> K[Xác thực]
 I --> K
 J --> K
 K --> L[Đánh giá cuốn chiếu trong tập học]
 K --> M[Loại bỏ nhóm biến trên xác thực]
 L --> N[Hiệu chỉnh khoảng bằng kỳ riêng]
 M --> N
 N --> O[Khóa cấu hình] --> P[Kiểm tra cuối] --> Q[Phân tích lỗi] --> R[Bảng điều khiển]
```

Đây là sơ đồ quan hệ dữ liệu. Mạng nhận trực tiếp 14 ngày tải, các mốc cơ sở không cần K-Means. Việc loại bỏ biến được tính cùng lượt học Ridge. Kiểm chứng bổ sung Hist31 trên các cửa sổ cũ diễn ra sau khi đã chọn, không dùng để quyết định lại. Sổ 01 khám phá toàn nguồn trước khi có mô hình, còn bảng lịch của sổ 02 dùng giai đoạn học.

## 1. Nhận nguồn

**Đầu vào và thao tác.** [scripts/download_data.py](../scripts/download_data.py), sổ 01, đọc tệp đã có trước khi cân nhắc tải. Đối chiếu tiêu đề trống rồi MT_001…MT_370. Ví dụ dấu phẩy trong 12,5 là phần thập phân. Tệp chứa 140.256 dòng × 371 cột, trong đó 51.894.720 ô tải.

**Bàn giao và rủi ro.** Tệp nguồn là đầu vào kiểm toán. Lẫn dấu phân cách có thể làm số hóa sai toàn bộ. Tệp ẩn danh không cung cấp tọa độ hay ngành nghề.

## 2. Kiểm tra chất lượng

**Đầu vào và thao tác.** [src/data.py](../src/data.py), các hàm prepare và aggregate, sổ 01–02. Đọc từng khối 2.048 dòng, so chỉ mục với mốc đầu dự kiến cộng bội 15 phút và kiểm tra số hữu hạn không âm. Sau 00h15 phải là 00h30. Sai lưới thì dừng. Mỗi chuỗi ghi nhận vị trí dương đầu.

**Bàn giao và rủi ro.** [audit.json](../results/experiments/audit.json) và [meters.csv](../results/experiments/meters.csv) không ghi nhận mốc thiếu, trùng hay số sai miền. Quên kiểm tra qua biên khối có thể làm dịch giờ. Không có ô trống chưa bảo đảm thiết bị đúng.

## 3. Khám phá dữ liệu

**Đầu vào và thao tác.** Sổ 01 tính thống kê theo điểm, vị trí 0, phân phối, ngoại lệ và tương quan. [src/eda.py](../src/eda.py), sổ 02, lấy tổng các công suất tại cùng thời điểm rồi bình quân theo lịch. Với Q1 = 10 và Q3 = 20, ngưỡng trên Q3 + 1,5 × IQR bằng 35. Chỉ đánh dấu để xem xét.

**Bàn giao và rủi ro.** Đỉnh trung bình 18h khoảng 249,77 MW. Tự tương quan ngày 0,9884 và tuần 0,9648 gợi ý thử hai độ trễ. Xu thế và số điểm tăng cũng có thể tạo tương quan. Bỏ khám phá dễ xóa đỉnh thật hoặc dùng trung bình gộp sai mục đích.

## 4. Từ phút tới giờ

**Đầu vào và thao tác.** Sổ 02, [src/data.py](../src/data.py). Lấy bốn khoảng đóng tại 00h15, 00h30, 00h45 và 01h00, ghi đầu ra 00h. Công suất giờ = ΣP/4. Ví dụ 4, 8, 12, 16 thành 10 kW. So tổng từng đồng hồ trước và sau.

**Bàn giao và rủi ro.** [hourly.parquet](../data/processed/hourly.parquet) chứa 35.064 × 370 số thực 32 bit. Sai lệch tối đa 0,1483 kWh mỗi chuỗi. Nhãn cuối khoảng là giả định có căn cứ ở biên tệp. Bỏ phép quy đổi sẽ làm quy mô tăng bốn lần, gộp giờ lại mất đỉnh ngắn.

## 5. Tạo trục ngày và chia tập

**Đầu vào và thao tác.** [src/features.py](../src/features.py) và [src/train.py](../src/train.py), sổ 06. Đổi ma trận giờ thành 1.461 ngày × 370 điểm × 24 giờ. Hồ sơ dùng 01/01/2011–31/03/2014. Nhãn học 01/04–30/06/2014. Xác thực 01/07–31/08. Hiệu chỉnh 01/09–31/10. Kiểm tra 01/11–31/12. Ví dụ ngày 01/11 có thể dùng 31/10 nhưng không dùng bất kỳ tải nào của 01/11.

**Bàn giao và rủi ro.** Mốc trong [lock.json](../results/experiments/lock.json) điều khiển mọi nhánh. Chia ngẫu nhiên làm rò rỉ tương lai. Chưa mô phỏng tình huống 23h hôm trước về muộn.

## 6. Tạo biến trước 00h

**Đầu vào và thao tác.** Sổ 03, hàm features và local_scale trong [src/features.py](../src/features.py). Lấy bốn trễ tại giờ đích. Năm thống kê trên mỗi cửa sổ 24, 48, 168 giờ luôn dừng lúc 23h hôm qua. Thêm 13 biến lịch, sáu biến hồ sơ, năm chỉ báo cụm. Chuẩn hóa tải bằng max(1, trung bình 14 ngày trước). Ví dụ nền 50 và tải 75 cho 1,5. Giờ h được mã hóa bằng sin và cos của 2πh/24.

**Bàn giao và rủi ro.** Có 43 biến sau khi ghép nhãn cụm. Tạo từng đợt thay vì lưu ma trận toàn bộ bốn năm. Nếu lấy cửa sổ kết thúc ngay trước giờ đích, bước 24 sẽ nhìn thấy tải của 23 giờ đầu. Điểm mới có nền nhỏ vẫn khó dự báo.

## 7. Học hồ sơ và phân cụm

**Đầu vào và thao tác.** Hàm profiles, sổ 03. Mỗi giờ chia cho nền hoạt động, sau đó chuẩn hóa theo điểm và nhóm theo khoảng cách. Điểm cách tâm A là 1 và tâm B là 3 nhận A. Thử K từ 2 đến 8. Chọn K = 5 vì độ tách bằng 0,4189 cao nhất.

**Bàn giao và rủi ro.** [clusters.csv](../results/metrics/clusters.csv), [centers.csv](../results/metrics/centers.csv) và profile.joblib cấp chỉ báo cho cây, Ridge và bảng phân nhóm. Thiếu cụm vẫn dự báo được nhưng mất góc nhìn hành vi. MT_178 mã −1 và cụm đơn cần giải thích riêng.

## 8. Lập mốc cơ sở

**Đầu vào và thao tác.** baseline và ets trong [src/features.py](../src/features.py), sổ 04. Lặp 23h, lặp cùng giờ hôm trước hoặc tuần trước, hoặc dự báo bằng mức L cộng mùa S. Nếu 23h bằng 10 nhưng 08h hôm qua bằng 30, hai mốc cho 08h là 10 và 30. ETS cập nhật mức và mùa sau khi lưu dự báo cả ngày.

**Bàn giao và rủi ro.** S24 đạt 55,06 kW xác thực. Các mốc đưa vào cùng bộ chấm. Không có mốc sẽ không biết liệu cây phức tạp có đáng dùng. Các mốc dễ lặp tải bất thường từ ngày trước.

## 9. Huấn luyện hồi quy và cây

**Đầu vào và thao tác.** matrix, ridge, predict trong [src/train.py](../src/train.py), sổ 04. Lấy 31 ngày cách ba ngày, tạo 275.280 hàng. Ridge chuẩn hóa theo cột trước khi phạt hệ số. Cây cộng 60 lần sửa phần dư. Ví dụ sửa 20 với tốc độ 0,1 làm tăng 2 trên thang đích. Chặn âm, nhân trả nền.

**Bàn giao và rủi ro.** Bốn mô hình lưu trong models. Hist31 đạt 53,37 kW xác thực. Ridge1 có vấn đề ngoại suy. Không thử nhánh này sẽ bỏ qua khả năng kết hợp lịch và trễ. Một quý không bao phủ mọi mùa.

## 10. Mạng đa lớp

**Đầu vào và thao tác.** [src/neural.py](../src/neural.py), sổ 05. Mỗi ngày và điểm có 336 đầu vào, hai lớp 128 và 64, trả 24 giá trị. Có 91 × 370 = 33.670 mẫu. Học từng lô 512, lưu lần tốt nhất và lần cuối. Ví dụ lỗi 1 và −2 cho MSE 2,5.

**Bàn giao và rủi ro.** MLP_CPU.joblib đạt vòng tốt nhất 24 và MAE kiểm tra 57,12. Bỏ nhánh này sẽ thiếu so sánh với học sâu. Đầu vào không có lịch tường minh. GRU mới có mã và chưa tạo dự báo.

## 11. Chọn bằng xác thực

**Đầu vào và thao tác.** [src/train.py](../src/train.py), sổ 06. So 10 cấu hình theo MAE = Σ|ŷ − y|/n trên cùng 62 ngày. Ví dụ hai lỗi 2 và −4 cho 3 kW. Chọn Hist31 với 53,3703, thấp hơn Hist15 khoảng 0,5001 kW.

**Bàn giao và rủi ro.** [validation.csv](../results/metrics/validation.csv) và validation.npz lưu lựa chọn. Thiếu giai đoạn riêng dễ dùng kết quả cuối để chọn lại. Chênh nhỏ không bảo đảm thứ hạng bền vững.

## 12. Kiểm tra cuốn chiếu

**Đầu vào và thao tác.** walk trong [src/train.py](../src/train.py) và [src/review.py](../src/review.py), sổ 06. Học từ 01/04 đến trước từng khối 14 ngày. Ví dụ lượt đầu học hết 05/05, chấm 06–19/05. Dựng lại tiền tố và học lại nhánh có tham số.

**Bàn giao và rủi ro.** [walk.csv](../results/metrics/walk.csv) cho Hist31 46,23 ± 5,47 kW. Nếu bỏ bước này sẽ không thấy S24 thắng một lượt. Các tập học giao nhau và chỉ ở mùa xuân, hè.

## 13. Đo giá trị từng nhóm biến

**Đầu vào và thao tác.** Sổ 06, vòng lặp ablate trong [src/train.py](../src/train.py). Giữ Ridge100 và mẫu học, lần lượt dùng 4, 17, 32, 38, 43 cột. Mức giảm = MAE cũ − MAE mới. Từ hồ sơ sang thêm cụm giảm 62,5755 − 60,0912 = 2,4843 kW.

**Bàn giao và rủi ro.** [ablation.csv](../results/metrics/ablation.csv) tách bằng chứng cho Ridge. Nếu bỏ qua, dễ coi mọi biến thêm đều có ích. Thứ tự thêm có ảnh hưởng. Không suy rộng sang cây.

## 14. Hiệu chỉnh khoảng

**Đầu vào và thao tác.** calibrate trong [src/metrics.py](../src/metrics.py), sổ 07. Với mỗi mô hình, điểm và bước, sắp 61 lỗi tuyệt đối của tháng 9–10. Lấy hạng làm tròn lên của 0,8 × 62, tức hạng 50. Dự báo 12 kW với q = 4 cho khoảng 8–16.

**Bàn giao và rủi ro.** intervals.npz giữ bán kính. Nếu bỏ qua sẽ không có căn cứ cho vùng cảnh báo. Phụ thuộc thời gian và đổi phân phối có thể làm hụt mục tiêu.

## 15. Khóa và kiểm tra cuối

**Đầu vào và thao tác.** [src/train.py](../src/train.py), sổ 07. Ghi dấu mã, mô hình, dữ liệu và tham số trước khi lập dự báo 61 ngày cuối. Ví dụ lúc 00h 02/11 đã biết tải 01/11. Không cập nhật trọng số theo tháng 11–12.

**Bàn giao và rủi ro.** test.npz gồm actual (thực tế), p_ (dự báo), q_ (bán kính) và chỉ mục. Mỗi mô hình có 541.680 dự báo. Nếu chọn lại theo thứ hạng này sẽ mất kỳ kiểm tra độc lập. Nhật ký mã cho thấy thứ tự thao tác nhưng không chứng minh người phát triển chưa từng thấy tệp gốc.

## 16. Phân tích lỗi

**Đầu vào và thao tác.** [src/metrics.py](../src/metrics.py) và [scripts/audit_v2.py](../scripts/audit_v2.py), sổ 07–08. So lỗi từng giờ và tỷ trọng từng điểm. Với 10 trên tổng 100 kW lỗi tuyệt đối, tỷ trọng là 10%. Kiểm định dùng một chênh lệch MAE mỗi điểm.

**Bàn giao và rủi ro.** [groups.csv](../results/metrics/groups.csv) và [nghiên cứu ngày lễ](../reports/audit_v2/christmas_hours.csv) cho thấy 25/12 có MAE 245,18. Chỉ nhìn MAE toàn kỳ sẽ bỏ sót ngày cần can thiệp. Không suy ra nguyên nhân đóng cửa.

## 17. Màn hình người dùng

**Đầu vào và thao tác.** [app/main.py](../app/main.py), [app/ui.py](../app/ui.py), [app/views.py](../app/views.py), sổ 08. Chọn mô hình, điểm và ngày để cắt mảng 24 giờ. Cờ ngoài khoảng khi y < cận dưới hoặc y > cận trên. MT_362 có 12/24 giờ ngoài khoảng ngày 25/12.

**Bàn giao và rủi ro.** Biểu đồ, bảng và CSV dùng cùng cận. Không tải lại dữ liệu gốc hay học lại khi đổi trang. Thiếu giao diện vẫn có thể tính lỗi nhưng khó truy vết từng điểm. Chưa có dự báo thời gian thực. [Phân tích chi tiết](04_PHAN_TICH_KET_QUA.md).
