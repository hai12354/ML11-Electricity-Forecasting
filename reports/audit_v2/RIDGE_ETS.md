# Biên bản kỹ thuật · Ridge1 và ETS

**Phạm vi.** Kiểm tra chỉ đọc trên bản đã khóa. Không khớp lại tham số. [Mã tái hiện](../../scripts/audit_v2.py), [hệ số và đóng góp](ridge.csv), [đối chiếu đầu ra](replay.csv), [38 dấu SHA-256](protected.json).

## Sự cố lớn ở Ridge1

Ridge1 cho MAE xác thực 215,3713 kW và kiểm tra 538,0873 kW. Dự báo trung bình chỉ 0,02385 kW trong khi thực tế 538,1063 kW. WAPE 99,996464% làm tròn thành 100%. Đây không phải lỗi tính phần trăm.

1. Đọc mô hình gồm StandardScaler (chuẩn hóa cột) và Ridge (hồi quy phạt L2). Khôi phục 275.280 hàng của 31 ngày học với cùng chỉ số lấy mẫu. Trung bình từng cột khớp bộ chuẩn hóa đã lưu. Hai mô hình dùng cùng 43 biến, trả đúng dự báo đã lưu trên xác thực và kiểm tra sau nhân nền, trong dung sai số thực. Không thấy bằng chứng nhầm thứ tự cột, nhầm mẫu số hoặc thay đổi bộ chuẩn hóa ở khâu suy luận.
2. Tách đóng góp trước chặn theo công thức b + Σ βⱼ (xⱼ − μⱼ)/σⱼ. Các con số dưới đây là **trên thang tỷ lệ so với nền**, chưa nhân kW. Không cộng trung bình từng biến trực tiếp vào MAE.
3. Trong giai đoạn học chỉ có tháng 4, 5, 6. Biến quý cố định. Biến tháng, sin tháng, cos tháng và mùa có thể phụ thuộc tuyến tính trên ba mức này. Hạng số của ma trận Gram đã chuẩn hóa là 40 trên 43. Số điều kiện của ZᵀZ + αI xấp xỉ 1.907.414 tại α = 1, so với 19.075 tại α = 100. Bộ giải Cholesky số thực 32 bit đã cảnh báo. Thặng dư tương đối của phương trình chuẩn khi tính lại bằng số thực 64 bit khoảng 7,51 × 10⁻⁶ và 5,08 × 10⁻⁶. Thặng dư nhỏ vẫn có thể đi kèm hệ số nhạy khi bài toán kém điều kiện.

|Cấu hình và kỳ|Hệ số chặn|Đóng góp tháng|Đóng góp sin tháng|Trung bình đầu ra thô|Tỷ lệ âm|
|---|---:|---:|---:|---:|---:|
|Ridge1 xác thực|1,0023|−1,781|+2,238|1,2877|0,037%|
|Ridge1 kiểm tra|1,0023|−4,636|+1,380|−2,2661|99,927%|
|Ridge100 kiểm tra|1,0017|+0,004|+0,002|1,0137|0,459%|

**Kết luận có bằng chứng.** Ngoại suy theo tháng và sự mất cân bằng giữa biến tuyến tính với biến chu kỳ kéo dự báo thô xuống âm. Hàm predict chặn tại 0 nên gần như mọi dự báo bằng 0. Việc chặn là quy tắc công suất không âm, không giải quyết ngoại suy. Độ nhạy số học và phạt yếu là hai cơ chế có thể cùng góp phần. Chưa tách riêng mức đóng góp của từng cơ chế. Việc kiểm tra mô hình lưu không chứng minh hoàn toàn không có lỗi huấn luyện.

## ETS có đúng tên?

Trong src/features.py, ngày đầu dùng L bằng trung bình 24 giờ, Sⱼ bằng phần lệch giờ j. Với mỗi ngày cần dự báo, lưu max(0, L + Sⱼ) cho cả 24 giờ trước khi cập nhật từ thực tế. Mỗi giờ dùng e = y − L − Sⱼ, sau đó L ← L + αe và Sⱼ ← Sⱼ + γe. Đây là đệ quy sai số cộng, không xu thế, mùa cộng, dạng ETS(A,N,A), với chặn âm ở đầu ra. Hai α cố định 0,05 và 0,20, γ cố định 0,15. Không có thủ tục tìm cực đại hợp lý, lựa chọn cấu trúc tự động hay khoảng tin cậy từ phân phối ETS.

Tái chạy đệ quy theo hai cấu hình cho kết quả bằng từng phần tử trong test.npz. Đổi dữ liệu ngày đích trong kiểm thử không đổi dự báo ngày đó. Hàm vẫn cần có mảng ngày thực tế để cập nhật tiếp, nên đây là bộ mô phỏng lịch sử, không phải giao diện dự báo trực tiếp. RMSE kiểm tra ETS0.2 là **401,83 kW**, khác con số 382,11 từng nêu trong tin nhắn bàn giao. Tệp chính thức không đổi.

## Thiết kế nghiên cứu mới, chưa triển khai

Dành mã `ridge-stability-v3` tại thư mục nghiên cứu riêng. Giữ năm 2014 đã phân tích làm dữ liệu phát triển. Thu thập kỳ mới có quyền sử dụng và giữ lại các tháng cuối hoàn toàn chưa xem. Chốt trước tiêu chí MAE, WAPE và tỷ lệ âm trước chặn. Chia các cửa sổ theo mùa trong phần phát triển.

So sánh lần lượt cùng α với bộ giải Cholesky 32 bit và phân rã giá trị kỳ dị 64 bit, có hoặc không có tháng tuyến tính và quý cố định, rồi quét ít mức phạt. Theo dõi hạng, số điều kiện, hệ số, phân phối trước chặn và sai số sau chặn. Ưu tiên lịch sử học phủ đủ năm nếu có. Chọn trên cửa sổ phát triển, hiệu chỉnh trên kỳ khác, khóa mã và chỉ mở kỳ độc lập một lần. Không ghi kết quả vào thư mục mô hình gốc.
