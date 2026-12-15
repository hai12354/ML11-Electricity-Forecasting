# Tuần 3 · Thực nghiệm

|Mục|Kết quả|
|---|---|
|Mạng 24 đầu ra, lưu và khôi phục, đường lỗi|MLP_CPU.joblib, MLP_CPU_last.joblib, MLP_CPU.csv và sổ 05. 24 vòng, 9,17 giây|
|PyTorch và CUDA|Chưa đạt. WinError 4551 khi nạp DLL. Chưa chạy GRU|
|Bốn cửa sổ|walk.csv, stability.csv. Hist31 đạt 46,23 ± 5,47 kW|
|Chỉ số, gộp và phân nhóm|test.csv, groups.csv. Mỗi tỷ lệ WAPE và MASE thiếu một điểm|
|Khoảng dự báo|models/intervals.npz và test.npz. Bao phủ 77,19%, rộng 155,89 kW|
|Loại bỏ thành phần|ablation.csv. Cụm giảm 2,48 kW so với hồ sơ, chỉ trễ vẫn thấp hơn|
|Wilcoxon|wilcoxon.csv. So với S24 có 326 điểm thắng và p hiệu chỉnh 2,50 × 10 mũ −38|
|Khóa trước kiểm tra và phân tích lỗi|experiments/lock.json, predictions/test.npz và sổ 08|

7/8 nhóm có bằng chứng thực thi. Mục khoảng dự báo đánh giá việc dựng và đo khoảng. Chưa đạt độ bao phủ danh nghĩa. Không điều chỉnh trên tập kiểm tra.
