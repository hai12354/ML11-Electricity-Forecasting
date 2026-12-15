# Đọc kết quả ML11 · điều gì đã được chứng minh?

**Kết luận điều hành.** Mỗi 00h hệ thống dự báo 24 giờ cho 370 điểm. Hist31 được chốt bằng sai số tuyệt đối trung bình tháng 7–8/2014. Trong tháng 11–12, nó giảm MAE 11,05% so với cùng giờ hôm qua. Tuy nhiên điểm lớn và ngày lễ vẫn là nguồn rủi ro. Không dùng kết quả này để cam kết hiệu năng ở thời điểm hiện tại.

## 1. Mẫu quan sát và điều kiện thí nghiệm

[UCI](https://doi.org/10.24432/C58C86) ghi 140.256 mốc 15 phút × 370 công tơ, thêm một cột mốc thành 371 cột. Có 51.894.720 ô tải, trong đó 10.457.342 ô 0 (20,1511%). Có 9.958.262 số 0 trước lần dương đầu, chiếm 95,23% tổng số 0 và 19,19% mọi ô tải. Còn 499.080 ô sau khi đã bắt đầu, khoảng 0,962% tổng số ô. 212/370 điểm (57,30%) chưa có số dương ngày đầu.

Nguồn ghi 0 cho giai đoạn một số điểm chưa được tạo. Không xác định được ngày đấu nối thật. Xóa mọi số 0 làm đứt lưới, đẩy tải trung bình lên và xóa cả những ngày dừng hoạt động. Ngược lại, coi toàn bộ số 0 đầu là nhu cầu bình thường có thể hạ nền giả tạo. Dự án giữ dữ liệu gốc và điều chỉnh mẫu số hồ sơ theo số ngày hoạt động, không đưa điểm chưa dương vào K-Means.

Một giờ có bốn mẫu. 140.256/4 = 35.064 giờ. Với 8, 12, 16, 20 kW, trung bình 14 kW và tổng điện năng 14 kWh. Không thấy mốc thiếu hoặc trùng. Quy tắc nhãn cuối khoảng dựa vào hai biên tệp. Tại 01h ngày 30/03/2014 chỉ 253 điểm bằng 0, nên không áp đặt đồng loạt quy ước đổi giờ. Dữ liệu giờ không giữ đỉnh ngắn, không phục hồi riêng từng giờ đã gộp tháng 10. Dữ liệu 2011–2014 thiếu thông tin thời tiết, giá và thay đổi công nghệ sau đó.

**Các giai đoạn.** Hồ sơ đến 31/03/2014. Nhãn huấn luyện tháng 4–6. Cây và Ridge lấy mỗi ba ngày được 31 ngày, mạng dùng cả 91 ngày. Xác thực 62 ngày tháng 7–8, hiệu chỉnh 61 ngày tháng 9–10, kiểm tra 61 ngày tháng 11–12. Mỗi cấu hình có 61 × 370 × 24 = **541.680 giá trị kiểm tra**. Các số đo trước mỗi 00h được cập nhật để tạo đầu vào, không dùng số đo của ngày đích.

## 2. Đối chiếu 10 cấu hình

|Cấu hình|MAE xác thực|MAE kiểm tra|RMSE|MASE|WAPE %|Giây|
|---|---:|---:|---:|---:|---:|---:|
|Giữ nguyên|310,46|177,85|1.039,35|3,778|33,05|0|
|S24|55,06|51,87|388,09|1,073|9,64|0|
|S168|71,45|54,30|511,16|1,060|10,09|0|
|ETS 0,05|57,65|51,72|378,64|1,031|9,61|0,19|
|ETS 0,20|63,45|55,13|401,83|1,093|10,24|0,19|
|Ridge1|215,37|538,09|2.548,40|11,449|99,9965|0,26|
|Ridge100|60,09|54,53|451,48|1,023|10,13|0,38|
|Hist15|53,87|45,78|376,99|0,911|8,51|4,90|
|Hist31|53,37|46,14|362,07|0,910|8,57|3,28|
|MLP CPU|70,12|57,12|396,69|1,223|10,61|9,17|

MAE và RMSE tính bằng kW. Các cột sau MAE xác thực đều đánh giá kỳ cuối, trừ thời gian. Mốc sao chép không học tham số, thời gian 0 là quy ước. ETS ghi thời gian cập nhật, mạng gồm đo lỗi mỗi vòng. Không suy từ một lần chạy rằng 31 lá luôn nhanh hơn 15 lá.

![So sánh các cấu hình quanh mốc S24](../reports/audit_v2/benchmark.png)

Hình tập trung vào bảy cấu hình có MAE từ 45 đến 58 kW. Bảng giữ đủ cả cấu hình thất bại. S24 có MAE thấp hơn S168 và cách giữ nguyên giá trị cuối. Một cách giải thích là nhịp của ngày vừa qua gần với ngày cần dự báo hơn. ETS 0,05 chỉ giảm 0,16 kW so với S24. Tăng α lên 0,20 làm MAE tăng 3,41 kW. Đệ quy ETS cộng không xu thế được tái hiện khớp dự báo lưu. Không có tối ưu hợp lý cực đại hoặc lựa chọn cấu trúc tự động.

**Chọn mô hình.** Trong kỳ chọn, Hist31 hơn Hist15 0,5001 kW. Trong kỳ cuối, Hist15 hơn 0,3626 kW về MAE, Hist31 lại giảm RMSE 14,92 kW. Quy tắc chọn là MAE xác thực. Dùng kỳ cuối để đổi người thắng sẽ biến kỳ này thành dữ liệu lựa chọn. Hist31 giảm 51,8741 − 46,1397 = 5,7345 kW, tương đương 100 × 5,7345/51,8741 = 11,05% so với S24.

**Mạng.** MLP nhận 336 số, hai lớp 128 và 64, 24 đầu ra. Vòng 24 có lỗi bình phương chuẩn hóa 0,0460 khi học và 2,5339 khi xác thực. Khoảng cách lớn nhưng đường xác thực vẫn giảm về cuối. Chưa thể quy hết cho quá khớp. Mạng thiếu cờ lịch, dùng đầu vào khác, học 91 ngày và tối ưu lỗi bình phương theo tỷ lệ. Nền của điểm mới rất thấp có thể làm tỷ lệ lớn. Không có thí nghiệm chỉ thay kiến trúc, không kết luận mạng nói chung kém hơn cây.

## 3. Đọc chỉ số đúng ngữ cảnh

Đặt e = ŷ − y là dự báo trừ thực tế. Với y = (1,3) và ŷ = (2,1), lỗi là (1,−2).

- MAE = Σ|e|/n = 1,5 kW. MSE = Σe²/n = 2,5 kW². RMSE = √MSE = 1,581 kW. Càng thấp càng tốt. RMSE phạt mạnh lỗi lớn. Hist31 có RMSE gấp 7,85 lần MAE. Riêng MT_362 đóng góp **57,04% tổng bình phương sai số**. MAE của điểm này 3.103,15 kW. MT_223 chỉ 0,027 kW nhưng tổng tải thực bằng 0 nên không xếp hạng năng lực theo MAE riêng lẻ.
- MASE = trung bình |e|/dᵢ. dᵢ là trung bình lỗi trễ ngày của từng điểm trong phần trước tháng 7, kể từ ngày bắt đầu dương. Nếu dᵢ = 2, ví dụ cho 0,75. Hist31 đạt 0,9097, thấp hơn 1 theo mốc lịch sử đã chuẩn hóa. Điều đó không chứng minh thắng S24 ở mọi khách hàng hay mọi kỳ.
- WAPE = 100Σ|e|/Σ|y|. Ví dụ là 75%. Hist31 có 8,5745 đơn vị lỗi tuyệt đối trên 100 đơn vị tải thực cộng gộp. WAPE không bị chặn trên ở 100%, không đếm dự báo đúng, nên không thể gọi là độ chính xác 91,43%. Trung bình tỷ lệ mỗi điểm hợp lệ là 10,58%. Chênh với gộp 8,57% phản ánh ảnh hưởng của trọng số quy mô.
- R² = 1 − Σe²/Σ(y − ȳ)². Ví dụ −1,5, Hist31 đạt 0,9789. Tổng phương sai giữa các điểm lớn làm mẫu số gộp cao. Một điểm tải không đổi không có R² xác định. WAPE và MASE mỗi chỉ số thiếu một điểm, không điền 0.
- Độ lệch trung bình Hist31 +13,19 kW. Có 42,92% quan sát dự báo thiếu và 57,05% thừa, phần còn lại bằng nhau. Trong các giờ đạt ngưỡng phân vị 95 tính riêng từng điểm ở phần học, 70,74% dự báo thiếu. Với chuỗi có nhiều 0, ngưỡng bằng 0 và phép so ≥ có thể bao gồm hơn 5% số giờ. Không đồng nhất nhóm này với đúng 5% giờ toàn danh mục.

## 4. Vì sao Ridge1 gần như bằng 0?

[Biên bản chẩn đoán và thiết kế kiểm chứng mới](../reports/audit_v2/RIDGE_ETS.md) · [Hệ số từng biến](../reports/audit_v2/ridge.csv)

Mô hình chuẩn hóa đúng trung bình 275.280 hàng học đã dựng lại. Tái sử dụng mô hình lưu cho kết quả khớp cả hai kỳ. Không có dấu hiệu sai thứ tự cột hoặc sai công thức WAPE. Trong tập học chỉ có tháng 4–6. Khi kiểm tra tháng 11–12, biến tháng đóng góp −4,636, sin tháng chỉ bù +1,380 trên thang chuẩn hóa. Trung bình đầu ra thô −2,266 và 99,927% đầu ra âm. Quy tắc chặn dưới tại 0 biến chúng thành dự báo 0, trung bình còn 0,02385 kW.

Hạng số của ma trận Gram là 40/43. Số điều kiện sau phạt α = 1 khoảng 1,91 triệu, sau phạt 100 khoảng 19 nghìn. Tương quan tuyến tính giữa nhiều cách mã hóa tháng, quý cố định và học trên một quý khiến ngoại suy nhạy. Cảnh báo bộ giải Cholesky 32 bit là có thật. Chưa thể quy toàn bộ nguyên nhân cho độ chính xác số hay tự khẳng định có lỗi lập trình. Phải đổi từng yếu tố trong thí nghiệm khác, chưa thực hiện ở đây.

## 5. Phân nhóm hành vi

![Đường khuỷu tay và PCA](../results/figures/pca.png)

Thử K từ 2 đến 8. Tổng bình phương trong nhóm giảm 6.163,43 xuống 2.158,46 khi tăng số tâm, không tạo một lựa chọn duy nhất. K = 5 có Silhouette (độ tách cụm) cao nhất 0,4189, Davies–Bouldin (tỷ số phân tán với khoảng cách tâm) thấp nhất 0,6785. Calinski–Harabasz (tỷ lệ phương sai giữa và trong nhóm) bằng 169,34, thấp hơn mức 176,05 tại K = 3. Silhouette của K = 4 là 0,4130, chỉ kém 0,0058. K = 5 hợp lý theo quy tắc chính nhưng còn chồng lấn. Không có ngưỡng tuyệt đối xác nhận loại khách.

|Cụm|Số điểm|Đỉnh và mức so với nền|Đáy|MAE kW|Cách đọc|
|---|---:|---|---|---:|---|
|C0|1|14h · 3,98|07h|23,73|MT_093 có đỉnh tập trung đầu chiều, cần xem riêng|
|C1|115|20h · 1,34|05h|37,43|Tăng về tối, biên độ vừa|
|C2|34|19h · 1,59|04h|152,35|Chênh ngày đêm rõ, cần kiểm tra điểm lớn|
|C3|214|17h · 1,26|03h|32,98|Nhóm đông, giờ đồng thời đáng theo dõi|
|C4|5|00h · 2,23|11h|10,94|Đỉnh đêm, WAPE vẫn 43,66%|
|Chưa gán|1|MT_178|—|451,11|Chỉ dương từ 18/07/2014, không dùng tương lai để gán|

Chia nền hoạt động có sàn 1 kW rồi chuẩn hóa từng giờ giúp phân nhóm theo dạng thay vì quy mô. PCA chỉ hiển thị hai chiều. MT_093 có thể là ngoại lệ hình dạng, chưa có bằng chứng là lỗi đo. Giữ K-Means cho diễn giải và tái hiện mô hình đã khóa. Lợi ích bắt buộc trong mô hình tương lai cần phép loại bỏ trên cây.

## 6. Đánh giá cuốn chiếu

|Học từ 01/04 đến|Xác thực năm 2014|Hist31|S24|Ridge100|S168|S24 trừ Hist31|
|---|---|---:|---:|---:|---:|---:|
|05/05|06–19/05|42,19|49,34|55,25|50,18|7,16|
|19/05|20/05–02/06|43,15|40,66|60,52|71,17|−2,48|
|02/06|03–16/06|54,18|55,62|66,11|89,70|1,44|
|16/06|17–30/06|45,42|47,39|71,93|79,50|1,97|
|Trung bình|MAE kW|46,23|48,26|63,45|72,64|2,02|
|Độ lệch chuẩn mẫu|kW|5,47|6,16|7,18|16,78|—|

Cửa sổ mở rộng giữ mốc đầu cố định. Cửa sổ trượt sẽ bỏ dần phần cũ. Hồ sơ trong mỗi lần đều kết thúc trước tháng 4. Học lại mô hình và bộ chuẩn hóa bằng phần có sẵn tương ứng. Hist31 thắng ba trên bốn, giảm trung bình 4,19% so với S24. Độ lệch chuẩn mẫu dùng mẫu số 3, thấp hơn 0,69 kW. Mốc tuần dao động mạnh nhất trong bốn cấu hình trên. Mốc giữ nguyên đạt 238,68 ± 26,88 kW. Một lần chia duy nhất có thể cho kết luận khác nếu rơi vào lượt hai. Bốn lượt có dữ liệu học giao nhau và không bao phủ mùa đông. Hist31 được kiểm chứng bổ sung sau khi chọn, không phải bằng chứng tiền đăng ký.

## 7. Thực nghiệm loại bỏ thành phần

|Biến tích lũy|Số biến|MAE xác thực|Thay đổi so với bước trước|
|---|---:|---:|---:|
|Bốn trễ|4|54,816|—|
|Thêm lịch|17|58,377|+3,561|
|Thêm thống kê trượt|32|57,989|−0,389|
|Thêm hồ sơ|38|62,575|+4,587|
|Thêm cụm|43|60,091|−2,484|

Cùng Ridge100, ngày học, xác thực và phép chia nền 14 ngày. Chỉ trễ vẫn có bước chuẩn hóa theo nền. Trễ cùng giờ đã chứa thông tin mùa vụ. Các biến lịch có thể lặp thông tin, biến quý không đổi và nhiều thống kê cùng cửa sổ tương quan. Chuẩn hóa cân thang đo, không làm các cột độc lập. Thêm biến có thể đổi phân bổ hệ số dưới phạt L2. Ridge cộng tuyến tính không tự học hiệu ứng giờ × loại ngày như cây. Đây là cơ chế khả dĩ, chưa có thí nghiệm cô lập từng nhân tố.

Bộ có cụm giảm 2,484 kW so với hồ sơ không cụm nhưng vẫn cao hơn chỉ trễ 5,275 kW. Mốc biến đều được chặn trước ngày đích. Kiểm thử sửa tương lai rồi đối chiếu 24 bước không thấy rò rỉ trong hàm tạo biến. Kiểm thử này không bảo đảm mọi quyết định nghiên cứu hoàn toàn độc lập với khảo sát toàn kỳ ở sổ 01.

## 8. Wilcoxon và độ lớn tác động

Ghép MAE của cùng điểm trên 61 ngày. Đặt Δ = MAE Hist31 − MAE đối chứng. Kiểm định hạng có dấu Wilcoxon xếp hạng |Δ| khác 0 rồi so tổng hạng dương và âm. H0 giả định chênh lệch đối xứng quanh 0. H1 có dịch chuyển hai phía. p là xác suất thấy thống kê cực đoan ít nhất như quan sát nếu H0 đúng. Với chín đối chứng, p hiệu chỉnh Bonferroni = min(1, 9p). Bác bỏ khi p hiệu chỉnh dưới 0,05.

Hist31 thắng S24 ở 326/370 điểm (88,11%). Trung vị Δ = −1,296 kW. Nhiều chênh cùng dấu và thứ hạng lệch khiến p hiệu chỉnh 2,50 × 10⁻³⁸. Không có nghĩa mọi điểm đều tiết kiệm chi phí. Với Hist15, Hist31 thắng 221 điểm, trung vị −0,025 kW nhưng MAE gộp lớn hơn. Một số thất bại có độ lớn đủ bù các thắng lợi nhỏ. p thô 0,02434 thành 0,21909 sau hiệu chỉnh. Chưa bác bỏ H0, cũng chưa chứng minh hai mô hình tương đương. Ghép theo điểm giảm phụ thuộc giờ liên tiếp, nhưng cùng thời tiết và lịch có thể khiến điểm đo phụ thuộc nhau.

## 9. Khoảng dự báo

Dùng Split Conformal Prediction (hiệu chỉnh tách mẫu) theo từng mô hình, điểm đo và bước. Với 61 ngày, lấy hạng làm tròn lên 0,8 × 62 = 50 của |e|. Khoảng [max(0, ŷ − q), ŷ + q]. Dự báo 10, q = 3 cho 7–13 kW, rộng 6. Giá trị 13 được tính trong khoảng. Tỷ lệ bao phủ đếm các giá trị trong cận, độ rộng bình quân lấy trung bình cận trên trừ cận dưới.

Bao phủ 77,19%, hụt 2,81 điểm phần trăm, 22,81% nằm ngoài, rộng 155,89 kW. Ngày không lễ đạt 78,18%, lễ 47,96%, độ rộng gần bằng nhau (155,89 và 155,87 kW). Hai ngày lễ trong 61 ngày kiểm tra giải thích khoảng 0,99 điểm phần trăm sụt giảm so với tỷ lệ không lễ. Ngay cả ngoài lễ vẫn hụt khoảng 1,82 điểm. Tháng 9–10/2014 không có ngày lễ theo lịch áp dụng. Phần dư hiệu chỉnh có thể không đại diện mùa đông. Điều kiện hoán đổi quan sát của lý thuyết không được bảo đảm cho chuỗi phụ thuộc.

**Chưa triển khai.** Hồi quy phân vị có thể ước lượng cận 10% và 90% bất đối xứng. Hiệu chỉnh theo bước đã có. Gộp phần dư đã chuẩn hóa theo cụm có thể tăng mẫu cho điểm mới. Chia ngày lễ và thường cần thêm nhiều năm, nếu thiếu phải có quy tắc quay về nhóm chung. Hiệu chỉnh thích nghi cập nhật mức sai phủ từ quan sát đã về, phải đánh giá trên giai đoạn mới. So độ rộng ở cùng mức bao phủ, không mở rộng tùy ý hay chỉnh theo kỳ kiểm tra này.

## 10. Nghiên cứu tình huống Giáng sinh

![Bốn góc nhìn ngày 25 tháng 12](../reports/audit_v2/christmas.png)

Ngày 24/12, thực đo trung bình mỗi điểm mỗi giờ 486,16 kW và dự báo 560,74. Ngày 25/12 giảm còn 300,98 kW (giảm 38,09%) nhưng dự báo vẫn 541,04 kW. MAE 245,18 và độ lệch +240,06 cho thấy chiều thừa chiếm ưu thế về độ lớn. Ngày 26/12 tải bật lên 528,62 kW trong khi dự báo 459,15 kW, lần này lệch −69,46. Có thể trễ ngày phản ứng chậm với nghỉ và mở lại. Chưa có lịch công việc xác nhận.

Bảng dưới lấy bình quân ngang 370 điểm theo từng giờ, đơn vị kW. Hai cận là trung bình cận cá nhân, **không phải khoảng đã hiệu chỉnh của tổng tải**. Tỷ lệ bao phủ được tính trên từng điểm trước khi lấy trung bình.

|Giờ|Đo|Dự báo|Lệch|MAE|Cận dưới|Cận trên|Bao phủ %|
|---|---:|---:|---:|---:|---:|---:|---:|
|00h|263,59|392,29|128,71|140,00|339,57|445,04|33,78|
|01h|247,43|343,03|95,60|110,39|289,39|396,86|34,59|
|02h|244,07|334,52|90,45|102,48|285,55|383,52|38,92|
|03h|240,97|327,45|86,48|94,76|280,46|374,47|41,62|
|04h|244,31|330,58|86,27|91,36|278,78|382,40|47,30|
|05h|237,50|346,33|108,83|112,67|294,87|397,84|41,08|
|06h|239,39|399,54|160,16|163,02|345,81|453,68|27,03|
|07h|241,33|438,96|197,63|200,46|388,73|489,63|17,03|
|08h|258,10|482,08|223,98|227,08|430,16|534,60|11,89|
|09h|285,74|585,97|300,23|304,50|503,05|669,32|12,43|
|10h|305,27|650,57|345,30|351,50|558,00|743,51|16,49|
|11h|321,64|667,97|346,33|354,91|564,87|771,27|12,43|
|12h|328,96|672,01|343,04|349,93|575,36|769,24|16,76|
|13h|331,76|669,67|337,91|342,06|566,12|773,91|16,76|
|14h|326,01|661,54|335,53|338,23|560,20|763,61|15,68|
|15h|330,15|671,11|340,96|343,95|567,12|775,77|17,03|
|16h|332,84|664,04|331,20|333,75|560,27|768,41|13,24|
|17h|354,18|693,21|339,03|341,41|591,48|795,52|11,35|
|18h|371,64|694,04|322,40|325,11|602,95|785,63|11,89|
|19h|368,39|669,90|301,51|304,06|580,94|759,15|15,41|
|20h|362,33|645,43|283,10|285,77|564,98|726,27|17,57|
|21h|355,67|625,10|269,42|272,07|537,95|712,41|20,54|
|22h|330,33|561,02|230,68|233,04|467,67|655,26|26,49|
|23h|301,99|458,56|156,57|161,75|384,17|533,22|37,03|

Khó nhất lúc 11h với MAE 354,91 kW, lớn hơn 04h khoảng 263,54 kW. Chỉ 12,43% số đo nằm trong khoảng lúc 11h. Bình quân cả ngày đạt 23,10%. Trong 370 điểm, 25 điểm có tổng tải ngày bằng 0.

|Điểm|Thực đo|Dự báo|MAE|Tỷ trọng tổng lỗi tuyệt đối|
|---|---:|---:|---:|---:|
|MT_279|0|10.785,73|10.785,73|11,89%|
|MT_362|23.104,17|32.241,37|9.137,20|10,07%|
|MT_370|6.460,02|15.354,46|8.894,44|9,80%|
|MT_196|10.011,28|17.981,92|7.970,64|8,79%|
|MT_208|3.330,80|5.808,51|2.477,72|2,73%|

Năm điểm chiếm 43,28% tổng lỗi tuyệt đối. MT_279 có tải bình quân 10.469,78 kW ngày 24, bằng 0 ngày 25, rồi 11.694,89 ngày 26. Cả nghỉ hoạt động lẫn vấn đề đo đều là giả thuyết cần xác minh. Không xóa ngày này. Trong buổi trình bày hãy mở MT_362 để thấy dự báo thừa dai dẳng rồi chuyển MT_279 để chỉ ra rủi ro quy mọi số 0 thành lỗi cảm biến.

[Đủ 370 điểm](../reports/audit_v2/christmas_meters.csv) · [Đủ 24 giờ](../reports/audit_v2/christmas_hours.csv) · [Trước và sau lễ](../reports/audit_v2/christmas_days.csv) · [Kết quả kiểm tra](../results/metrics/test.csv) · [Kiểm định](../results/metrics/wilcoxon.csv)

## 11. Điều có thể bảo vệ

Có bằng chứng cho lợi ích của Hist31 so với lặp hôm trước trong kỳ này. Chưa có căn cứ cho tuyên bố mọi khách hàng đều tốt hơn, khoảng luôn đạt 80%, mạng học sâu luôn thua cây, hoặc mô hình sẵn sàng dùng trực tiếp. Giữ bản khóa hiện tại làm mốc. Thí nghiệm tiếp theo cần kỳ độc lập, dữ liệu nghỉ và quy tắc đánh giá định trước.
