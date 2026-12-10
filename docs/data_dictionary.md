# Từ điển dữ liệu ElectricityLoadDiagrams20112014

Dữ liệu gốc nằm ở `data/raw/LD2011_2014.txt`. Tệp văn bản dùng dấu chấm phẩy (`;`) để phân tách cột và dấu phẩy (`,`) làm dấu thập phân. Dòng đầu là tiêu đề. Mỗi dòng tiếp theo chứa mốc thời gian và số đo phụ tải của 370 khách hàng.

| Tên cột trong tệp gốc | Số cột | Kiểu khi đọc | Đơn vị hoặc định dạng | Ý nghĩa |
| --- | ---: | --- | --- | --- |
| Ô tiêu đề rỗng ở cột đầu | 1 | Chuỗi biểu diễn ngày giờ | `YYYY-MM-DD HH:MM:SS` | Mốc đo theo giờ địa phương Bồ Đào Nha. Chuỗi gốc không ghi độ lệch UTC. |
| `MT_001` đến `MT_370` | 370 | Số thực | kW | Mỗi cột tương ứng với một khách hàng hoặc điểm đo. Tên cột có tiền tố `MT_` và số thứ tự ba chữ số liên tiếp từ `001` đến `370`. |

## Phạm vi và quy ước

- Tệp có 140.256 dòng dữ liệu và 371 cột. Mốc đầu là `2011-01-01 00:15:00`, mốc cuối là `2015-01-01 00:00:00`, với bước 15 phút.
- Theo UCI, mỗi ngày có 96 số đo. Khi chuyển sang giờ mùa hè vào tháng 3, các giá trị trong khoảng 01:00–02:00 được ghi bằng 0. Khi quay về giờ chuẩn vào tháng 10, khoảng này gộp lượng tiêu thụ của hai giờ.
- Theo UCI, bộ dữ liệu không có giá trị thiếu. Các khách hàng bắt đầu xuất hiện sau năm 2011 được ghi 0 cho giai đoạn trước khi có số đo. Giữ nguyên các giá trị này trong tệp gốc.
- UCI hướng dẫn chia giá trị kW cho 4 để quy đổi sang kWh theo khoảng 15 phút. Script tải và kiểm tra giữ nguyên đơn vị của tệp gốc.

Nguồn và giấy phép CC BY 4.0. Trindade, A. (2015). [ElectricityLoadDiagrams20112014, UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/321/electricityloaddiagrams20112014). [DOI 10.24432/C58C86](https://doi.org/10.24432/C58C86).
