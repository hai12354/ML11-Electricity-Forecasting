# Tuần 2 · Đặc trưng và học máy

|Mục|Bằng chứng|
|---|---|
|Trễ, cửa sổ, lịch, hồ sơ|src/features.py, sổ 03, test_lag_roll|
|Tính nhân quả 24 bước|test_causality tham số hóa từ 0 đến 23|
|K-Means, đường khuỷu tay, PCA, ba hệ số|k.csv, centers.csv, clusters.csv, pca.png|
|Naive, S24, S168 và ETS|Sổ 04, predictions/validation.npz|
|Ridge và cây, lựa chọn giới hạn|models, validation.csv, lock.json|
|So sánh nhãn cụm và đánh giá|ablation.csv, sổ 06, hình 14–15|

6/6 nhóm có bằng chứng. K = 5, hệ số Silhouette 0,4189. Hist31 có MAE xác thực 53,3703 kW, S24 55,0571. Cụm đơn và MT_178 cần đọc riêng. Ridge1 phát cảnh báo ma trận kém điều kiện. Thời gian mô hình lưu trong results/metrics/validation.csv.
