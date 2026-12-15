# Sổ tay thuật toán theo mô hình đã lưu

Mọi ví dụ nhỏ dưới đây là phép tính minh họa. Các MAE báo cáo được tính trên dữ liệu thật, đơn vị kW. Dùng o là thời điểm 00h, h là bước 1…24, t = o + h − 1 là giờ đích. Ký hiệu y là số đo, ŷ là dự báo. Trong các mô hình có chuẩn hóa, tải được chia cho trung bình 14 ngày gần nhất với sàn 1 kW rồi nhân lại khi dự báo.

## 03 · K-Means và PCA

**K-Means (phân cụm theo tâm)** tìm nhóm có đường tải một ngày gần nhau. Mỗi khách hàng cho 24 trung bình giờ trên các ngày kể từ ngày hoạt động đầu đến hết 31/03/2014, có tính cả ngày tải 0 sau khi hoạt động. Chia cho nền hoạt động với sàn 1 kW, sau đó chuẩn hóa từng cột giờ theo 369 điểm có lịch sử. Nếu bỏ bước đầu, khoảng cách có thể chủ yếu phản ánh quy mô. Nếu bỏ bước sau, giờ biến thiên rộng dễ lấn át các giờ ổn định.

Cho xᵢ là hồ sơ thứ i, tâm μⱼ của nhóm j. Gán cᵢ = argminⱼ ‖xᵢ − μⱼ‖², sau đó thay μⱼ bằng trung bình xᵢ trong nhóm. Lặp đến khi tâm ổn định. Ví dụ một chiều với các giá trị 1, 2, 8 và hai tâm 1, 8, nhóm đầu nhận 1, 2 nên tâm mới là 1,5. Tổng bình phương nội cụm là 0,5. Thử K = 2…8, mỗi K dùng 15 khởi tạo, hạt giống 110. Chọn hệ số bóng lớn nhất, đối chiếu độ phân tán nội cụm. Cách này dễ giải thích nhưng nhạy với ngoại lệ và dạng nhóm không tròn.

**PCA (phân tích thành phần chính)** chỉ phục vụ hiển thị. Từ ma trận chuẩn hóa Z, tìm hướng đơn vị v làm phương sai của Zv lớn nhất. Hướng tiếp theo vuông góc với hướng trước. Với hai điểm (1,1) và (−1,−1), hướng (1,1)/√2 cho tọa độ ±√2. Trong dự án chiếu 24 chiều xuống hai trục sau khi gán cụm. Khoảng cách trên hình có thể bị méo vì mất 22 chiều. Không dùng tọa độ chiếu để gán lại khách hàng. Không gán tên ngành.

Chọn K = 5 để mô tả. Chỉ tiêu Silhouette (độ tách cụm) 0,4189 cho thấy còn chồng lấn. Hồ sơ C0 chỉ có MT_093, tải 14h gần 3,98 lần nền. Kiểm tra riêng lịch sử điểm này thay vì mặc định nó sai. Khi dự báo cho điểm mới, mã −1 có tất cả biến chỉ báo cụm bằng 0. Đây là phương án dự phòng chưa được chứng minh khái quát.

## 04 · Dự báo cơ sở và học máy

**Naive Forecast (giữ giá trị gần nhất)** dùng ŷₜ = y[o−1]. Nếu 23h là 12 kW, cả 24 đầu ra là 12. Không có tham số cần học. Dễ triển khai khi tải rất phẳng, nhưng không theo kịp giờ mở cửa. MAE 177,85.

**Seasonal Naive (sao chép cùng giờ theo mùa)** lấy ŷₜ = y[t−m]. Tham số m = 24 hoặc 168. Nếu 15h hôm qua là 80 và 15h cùng thứ tuần trước là 110, hai dự báo lần lượt là 80 và 110. S24 phản ứng nhanh với mức tải mới, S168 bảo toàn thứ. Cả hai dễ sai khi ngày trước hoặc ngày đích là ngày lễ. MAE lần lượt 51,87 và 54,30. Chỉ dùng nếu lịch sử đủ và lưới đều. Đối chứng này giúp đo lợi ích thật của mô hình phức tạp.

**ETS (san bằng mũ theo mức và mùa)** dùng sai số cộng, không xu thế, mùa cộng chu kỳ 24. Khởi tạo L bằng trung bình ngày đầu và Sⱼ bằng tải giờ j trừ L. Trước mỗi ngày phát hành cả 24 dự báo max(0,L+Sⱼ). Khi đã biết đo thực từng giờ, tính e = y − L − Sⱼ. Cập nhật L ← L + αe và Sⱼ ← Sⱼ + γe. Ví dụ L = 50, S = 10, y = 70, α = 0,05 và γ = 0,15 cho e = 10, L mới 50,5 và S mới 11,5. Lần sau phụ thuộc cả 23 lần cập nhật mức còn lại. Hệ số γ cố định 0,15. Với α = 0,05 và 0,2, MAE là 51,72 và 55,13. Hợp cho mùa ổn định, tiết kiệm bộ nhớ, thiếu cơ chế xu thế hay lịch nghỉ. Đây là đệ quy điểm dạng ETS(A,N,A) có chặn âm, không tự ước lượng tham số bằng hợp lý cực đại.

**Ridge Regression (hồi quy tuyến tính phạt L2)** tìm β tối thiểu hóa ‖y − Xβ‖² + α‖β‖², không phạt hệ số chặn. X gồm các biến đã chuẩn hóa theo tập học. Ví dụ sau khi định tâm với x = (−1,1), y = (−2,2), nghiệm một chiều bằng 4/(2 + α), nên α = 2 cho β = 1. Phạt mạnh làm nhỏ hệ số, giảm độ nhạy khi cột gần trùng. Không tự tạo tương tác. Dùng khi quan hệ gần tuyến tính và miền dự báo nằm gần miền học. Trong dự án bộ giải Cholesky dùng số thực 32 bit, α = 1 hoặc 100. Ridge100 đạt MAE 54,53. Ridge1 đạt 538,09. Đầu ra âm trước chặn tới 99,93% vì tổ hợp biến tháng ngoại suy mạnh. Xem biên bản chẩn đoán thay vì loại bỏ kết quả xấu.

**HistGradientBoosting (tăng cường cây theo khoảng giá trị)** gom giá trị thành các khoảng, chọn điểm chia làm giảm lỗi và cộng cây sửa phần dư. Với mất mát bình phương, F mới = F cũ + η × g(X), trong đó g xấp xỉ y − F cũ. Nếu F = 100, g = 20 và η = 0,1 thì F mới bằng 102. Mỗi hàng đại diện một điểm và một giờ. Dùng chung một mô hình cho 24 hàng, 43 biến, 60 vòng, 15 hoặc 31 lá tối đa, không chia ngẫu nhiên để dừng. Xử lý tốt tương tác giờ và tải trước, khó ngoại suy xu thế chưa thấy. Hist31 được chọn vì MAE xác thực 53,37 thấp hơn 53,87. Trên kiểm tra MAE lần lượt là 46,14 và 45,78, còn RMSE của Hist31 thấp hơn. Không thay đổi tiêu chí sau khi xem kết quả.

## 05 · Mạng đa lớp và mạng hồi tiếp

**MLP (mạng truyền thẳng đa lớp)** ghép 14 ngày thành 336 đầu vào mỗi điểm. Chia nền, chặn trên 12 lần nền. Hai lớp ẩn 128, 64 nút lần lượt tính a = max(0, Wx + b), với W là trọng số, b là độ lệch. Lớp cuối tuyến tính trả 24 số. Một nút có x = (1,2), W = (2,−1), b = 1 cho giá trị 1. Học bằng lỗi bình phương và Adam (tối ưu mô men thích nghi), tốc độ 0,001, lô 512, không xáo trộn. Sau mỗi vòng duyệt toàn bộ tập học, lưu mạng có MSE xác thực thấp nhất. Dừng nếu bốn vòng liên tiếp không cải thiện, tối đa 24.

Bản đã chạy dùng scikit-learn trên CPU, không phải PyTorch. Lợi thế là học quan hệ phi tuyến giữa 24 giờ, nhược điểm là nhiều trọng số, không trực tiếp thấy biến lịch và nhạy khi nền thay đổi. MAE 57,12 so với 46,14 của Hist31. Không thể kết luận mọi mạng đều kém. Cây dùng 31 ngày lấy cách ba ngày, mạng dùng 91 ngày liên tục và đầu vào khác. Chỉ nên tăng kiến trúc sau khi kiểm soát đầu vào và ngân sách.

**GRU (mạng hồi tiếp có cổng)** chỉ có mã nghiên cứu. Mỗi bước là một ngày 24 giá trị, trạng thái ẩn 48 chiều rồi chiếu ra 24 đầu ra. Cổng đặt lại r điều chỉnh phần lịch sử dùng tạo ứng viên h̃, cổng cập nhật z phối trộn h mới = (1 − z)h̃ + z h cũ. Nếu z = 0,75, h cũ = 4 và ứng viên = 8 thì h mới = 5. Mạng chia sẻ trọng số theo thời gian nên có thể học sự chuyển tiếp giữa ngày, nhưng khó huấn luyện và cần kiểm tra thêm. Chưa có MAE, thời gian GPU hoặc bằng chứng vượt MLP. Không đưa vào bảng xếp hạng.
