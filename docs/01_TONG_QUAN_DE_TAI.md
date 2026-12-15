# Khi nào cần bao nhiêu điện?

Hãy hình dung bạn phụ trách mua điện cho một danh mục 370 công tơ. Mỗi nửa đêm, bạn cần biết sáng mai tải tăng lúc mấy giờ, mức lớn nhất khoảng bao nhiêu và khi nào cần dự phòng. Một con số cho cả ngày chưa đủ. Hai ngày có thể tiêu thụ cùng điện năng, nhưng một ngày dồn vào buổi trưa và ngày kia trải đều.

## Một ví dụ bằng số

Phụ tải điện là nhu cầu công suất tại một thời điểm hay trung bình trong một khoảng đo. Công suất kW cho biết mức sử dụng điện nhanh hay chậm. Điện năng kWh là lượng đã dùng. Với công suất P trong khoảng Δt tính bằng giờ, E = P × Δt.

Một điểm có bốn số đo 8, 12, 16, 20 kW trong bốn khoảng bằng nhau. Điện năng từng khoảng là 2, 3, 4, 5 kWh, tổng 14 kWh. Công suất trung bình giờ là 14 kW. Số 56 chỉ là tổng các nhãn công suất. Gộp giờ giảm bốn lần số dòng nhưng làm biến mất đỉnh ngắn 20 kW. Vì thế kết quả thích hợp lập lịch theo giờ, không đánh giá quá tải từng phút.

Nếu đặt 100 kW trong một giờ và thực tế cần 130 kW, phần thiếu tương ứng 30 kWh. Nếu thực tế chỉ cần 70 kW thì đặt dư 30 kWh. Sai số tuyệt đối bằng nhau nhưng hậu quả có thể khác. Điều độ quan tâm khả năng đáp ứng, bộ phận mua điện quan tâm lượng đặt dư và giá mua bù, người quản lý năng lượng cần biết điểm nào bất thường. Dữ liệu không chứa đơn giá nên không kết luận số tiền tiết kiệm.

## Bài toán học máy

[UCI ElectricityLoadDiagrams20112014](https://doi.org/10.24432/C58C86) có 370 chuỗi ẩn danh. Một mã MT chỉ là một điểm đo. Không biết đó là nhà ở hay cơ sở sản xuất. Một hàng nguồn có thời gian và 370 công suất. Sau khi gộp, mô hình nhận lịch sử, đặc trưng lịch và hồ sơ đã biết. Mỗi ngày trả 8.880 dự báo điểm kèm 8.880 cặp cận. Giá trị cần dự đoán liên tục nên đây là **hồi quy chuỗi thời gian nhiều bước**. Chỉ báo ngoài khoảng được tính thêm sau khi có thực tế.

Time Series Forecasting (dự báo chuỗi thời gian) buộc ta đặt câu hỏi “Lúc phát hành đã biết gì?”. Muốn dự báo 23h ngày 25/12 từ 00h cùng ngày, có thể dùng 23h ngày 24/12. Không được dùng 22h ngày 25/12. Chia ngẫu nhiên có thể đưa tương lai vào tập học và cho hai cửa sổ gần như trùng nhau rơi vào hai tập.

## Vì sao cần nhiều cách so sánh?

- Sao chép cùng giờ hôm qua là đối chứng dễ hiểu. Nếu mô hình phức tạp không vượt được đối chứng thì cần cân nhắc chi phí duy trì.
- Machine Learning (học máy) với Ridge và cây cho phép kiểm tra quan hệ tuyến tính và tương tác phi tuyến. Ví dụ, thứ Hai có thể khác Chủ nhật chủ yếu trong giờ làm việc.
- Deep Learning (học sâu) với mạng đa lớp kiểm tra liệu 14 ngày liên tiếp có đủ để học hình dạng ngày tiếp theo. Mạng CPU có MAE 57,12 kW, cao hơn Hist31. Kết quả phản ánh cấu hình và dữ liệu đầu vào cụ thể.
- K-Means (phân cụm theo tâm) tóm tắt điểm nào có giờ đỉnh tương tự. Đây là học không giám sát vì không có nhãn loại khách. Cụm cũng được thử như biến dự báo. Mức lợi ích cần kiểm tra riêng từng thuật toán.

## Hiểu khoảng 80%

Nếu dự báo 100 kW và bán kính 15 kW, khoảng là 85–115 kW. Đo được 117 gây cảnh báo vượt trên. Mục tiêu là khoảng 80% số đo của nhiều lần đánh giá nằm trong các cận. Không có cam kết mọi giờ trong ngày cùng được bao phủ. Xác suất xảy ra sự cố cũng không được suy ra từ cảnh báo.

Trên 61 ngày kiểm tra, Hist31 đạt 77,19%, riêng ngày lễ chỉ 47,96%. Người vận hành phải xem cả độ rộng và độ bao phủ. Một dải quá rộng có thể ít hữu ích dù hiếm khi vượt cận.

## Dùng sản phẩm đúng phạm vi

Ứng dụng trình diễn kiểm thử lịch sử tại Bồ Đào Nha, so sánh mô hình, tìm điểm tải lớn và xem ngày sai số cao. Dữ liệu kết thúc năm 2014. Giá điện, thời tiết, xe điện, điện mặt trời và lịch vận hành có thể khác hiện nay. Muốn dùng thực tế phải có dữ liệu mới, quy tắc nhận công tơ trễ, thông tin có sẵn đúng giờ và một đợt đánh giá độc lập. Xem [quy trình](02_QUY_TRINH_XU_LY.md).
