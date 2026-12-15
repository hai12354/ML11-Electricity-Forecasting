# Lộ trình theo quyết định và bằng chứng

Mức chi phí **thấp** dùng lại bảng, hồ sơ hoặc kiểm tra bằng CPU. **Vừa** cần chạy nhiều lượt trên từng khối. **Cao** cần nguồn dữ liệu, GPU, dịch vụ hoặc vận hành dài hạn. Tiêu chí dưới đây là đề xuất kỹ thuật, không phải yêu cầu của giảng viên.

## P0 · Trước khi nộp

|Việc và lý do|Lợi ích|Độ khó / chi phí|Điều kiện và rủi ro|Tiêu chí đạt và mức phù hợp|
|---|---|---|---|---|
|Đối chiếu đề cương vì lịch tuần chưa xác nhận|Tránh thiếu định dạng và mục bắt buộc|Dễ / thấp|Cần bản chính thức, tránh suy đoán|Mỗi điều có minh chứng, còn mở, cần cho nhóm|
|Kiểm tra chỉ số vì số làm tròn có thể gây hiểu nhầm|Đúng đơn vị và thứ hạng|Vừa / thấp|Cần bản khóa và dự báo, tránh ghi đè|So 10 cấu hình và 9 p, đã làm, cần cho nhóm|
|Ridge1 gần 0|Tách lỗi suy luận khỏi ngoại suy|Vừa / thấp|Cần hệ số và dữ liệu học, chưa cô lập sai số bộ giải|Tái hiện tỷ lệ âm và giải thích từng biến, đã làm. Nghiên cứu mới tách riêng|
|Xác minh ETS|Dùng đúng tên thuật toán|Vừa / thấp|Không gọi là tự động tối ưu|Hai chuỗi khớp và lưu trước cập nhật, đã làm|
|Chạy lại sổ|Có thể học và tái lập|Vừa / thấp|Cần kernel ml11, kiểm tra ghi chú cá nhân trước khi sinh lại|Không lỗi, không ô trống, nhận xét dưới từng hình và bảng, đã làm|
|Kiểm tra ứng dụng|Giảm rủi ro khi trình diễn|Vừa / thấp|Cần Chromium và máy cục bộ, màn hình thật có thể khác|35 lượt chụp, đổi bộ lọc, CSV 24 hàng, kiểm tra thêm trên máy chiếu|
|Duyệt Word, PDF và slide|Tránh mất hình, lỗi chữ|Dễ / thấp|Cần phiên Office có giao diện|Cập nhật mục lục, rà từng trang và ghi chú. Phần Office còn mở|
|Đồng nhất thông tin|Tránh số cũ giữa báo cáo, ứng dụng và sổ|Vừa / thấp|Nguồn tham chiếu là tệp dự báo gốc|Đối chiếu mô hình, MAE, bao phủ, kỳ kiểm tra và mẫu lễ. Phù hợp phạm vi nhóm|

## P1 · Nâng chất lượng nghiên cứu

Chưa triển khai thí nghiệm mới. Dùng phiên bản riêng, khóa tiêu chí trước khi mở dữ liệu đánh giá mới. Báo cả chi phí và sai số theo nhóm.

|Đề xuất và lý do|Lợi ích|Độ khó / chi phí|Điều kiện và rủi ro|Tiêu chí thành công và phạm vi|
|---|---|---|---|---|
|Hồi quy phân vị và hiệu chỉnh tách mẫu vì khoảng hụt 2,81 điểm|Cận bất đối xứng, độ rộng thay đổi|Vừa / vừa|Cần kỳ hiệu chỉnh mới, hai phân vị có thể cắt nhau|Gần 80% hơn ở độ rộng tương đương trên kỳ mới, phù hợp mở rộng|
|Hiệu chỉnh theo cụm và loại ngày, đã có theo bước|Chia sẻ thông tin cho điểm mới|Vừa / vừa|Cần đủ ngày lễ nhiều năm, nhóm nhỏ dễ nhiễu|So độ bao phủ từng nhóm và quy tắc dự phòng khi thiếu mẫu. Phù hợp nếu có dữ liệu|
|Hiệu chỉnh thích nghi vì hành vi thay đổi|Phản ứng với độ bao phủ trượt|Khó / vừa|Cần số đo về đúng thứ tự, cập nhật quá nhanh gây dao động|Mô phỏng từng ngày, giảm sai lệch bao phủ và giữ độ rộng hợp lý. Đề tài bổ sung|
|Lịch nghỉ, trước và sau lễ|Giảm lỗi đóng hoặc mở lại|Vừa / thấp|Lịch phải biết lúc phát hành, tránh dùng dấu hiệu sau sự kiện|Đánh giá nhiều ngày lễ độc lập và không làm xấu ngày thường. Phù hợp|
|Khách mới và nhóm tải lớn|Giảm phụ thuộc một số đồng hồ|Vừa / vừa|Cần số ngày hoạt động và ngưỡng học từ quá khứ, rủi ro cụm đơn|So MAE và WAPE vĩ mô trên nhóm mới, báo nhóm chưa đủ mẫu. Phù hợp|
|Biến lịch và Ridge ổn định|Giảm ngoại suy và đa cộng tuyến|Vừa / vừa|Cần nhiều mùa, thử từng thay đổi thay vì thay cùng lúc|Theo dõi số điều kiện, tỷ lệ âm và MAE qua mùa. [Thiết kế riêng](../reports/audit_v2/RIDGE_ETS.md)|
|GRU khi PyTorch được phép|Kiểm chứng lợi ích trạng thái chuỗi|Khó / cao|Máy được phép nạp DLL, không thay chính sách. Rủi ro quá khớp|Cùng giai đoạn, ngân sách và số liệu CPU/GPU. Có thể bỏ nếu không đủ điều kiện|
|Tối ưu cây và loại bỏ biến trên cây|Xác định có thực sự cần cụm|Vừa / vừa|Giới hạn lưới lá, tốc độ và số vòng. Không chọn theo kỳ cuối|So có và không nhãn trên cùng cửa sổ, cùng thời gian học. Phù hợp|

## P2 · Vận hành tương lai

|Đề xuất và lý do|Lợi ích|Độ khó / chi phí|Điều kiện và rủi ro|Tiêu chí thành công và phạm vi|
|---|---|---|---|---|
|48 giờ và 7 ngày cho lập lịch dài hơn|Mở rộng kế hoạch mua|Khó / cao|Trễ 24 không còn hợp lệ ở mọi bước, tránh dùng tương lai|Đủ 48 hoặc 168 đầu ra và kiểm tra nhân quả mỗi bước, đề tài sau|
|Thời tiết|Giải thích nhu cầu theo nhiệt độ|Vừa / vừa|Cần vị trí hợp pháp và bản dự báo thời tiết từng thời điểm. Không lấy quan trắc tương lai|Kiểm chứng có và không thời tiết qua mùa, phù hợp nếu có nguồn|
|Dữ liệu điện gần đây|Đánh giá khả năng chuyển miền|Khó / cao|Quyền sử dụng và ẩn danh công tơ, rủi ro khác đơn vị|Kiểm toán lưới và giữ kỳ mới độc lập. Cần đối tác|
|Dự báo trực tiếp|Tự động phát hành 00h|Khó / cao|Có luồng đo, dấu thời gian tiếp nhận và phương án khi trễ|Đủ 24 giờ trước hạn và có nhật ký xử lý thiếu dữ liệu. Ngoài phạm vi hiện tại|
|Phát hiện bất thường|Ưu tiên kiểm tra công tơ|Vừa / vừa|Cần nhãn sự cố, không mặc định ngoài khoảng là lỗi|Đo tỷ lệ cảnh báo đúng, bỏ sót và cảnh báo mỗi ngày. Có thể làm thử|
|Model Drift (trôi dạt mô hình)|Phát hiện lỗi tăng sau triển khai|Vừa / thấp|Cần số đo sau dự báo, tránh báo động giả ngày lễ|Theo dõi MAE, độ bao phủ và tỷ lệ 0 theo tuần. Có thể mô phỏng|
|Huấn luyện lại có kiểm soát|Thích ứng mà vẫn khôi phục được|Khó / cao|Kho phiên bản, kiểm định và phê duyệt, rủi ro thay mô hình tốt bằng bản kém|Bản mới vượt đối chứng trên kỳ mới và khôi phục được. Sau đồ án|
|REST API (giao diện lập trình qua HTTP)|Cho ứng dụng khác đọc kết quả|Vừa / vừa|Định nghĩa mã điểm, xác thực và giới hạn truy cập|Kiểm tra hợp đồng dữ liệu, đơn vị, phản hồi sai mã và độ trễ. Phù hợp bản thử|
|Triển khai thực tế|Cung cấp dịch vụ ổn định|Khó / cao|Hạ tầng, quyền riêng tư, vận hành và kế hoạch gián đoạn|Đo độ sẵn sàng, nhật ký phát hành và phục hồi khi lỗi. Cần tổ chức vận hành|

**Khuyến nghị cho buổi bảo vệ.** Tập trung vào tính nhân quả, cơ chế Ridge1 và Giáng sinh. Nếu chỉ có thời gian làm thêm một thí nghiệm, chọn loại bỏ nhãn cụm trên cây ở kỳ phát triển mới. Đây là cách trực tiếp kiểm tra một câu hỏi còn bỏ ngỏ mà không cần thêm thuật toán.
