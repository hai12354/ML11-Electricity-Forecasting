# Tuần 1 · Dữ liệu

|Mục đối chiếu|Bằng chứng|
|---|---|
|Nghiệp vụ, đầu vào và đầu ra|Sổ 01, chương 1 báo cáo|
|Kiểm tra nguồn, lưới thời gian và giá trị|results/experiments/audit.json, tests/test_ml11.py|
|Từ điển và ví dụ|docs/data_dictionary.md và results/experiments/meters.csv|
|Phân phối, ngoại lệ, số 0, tương quan|Sổ 01, descriptive.csv|
|Lịch, xu thế, ngày lễ, mùa, 24/168 giờ|Sổ 02, year_month.csv, week_profile.csv, seasonality.csv và holiday.csv|
|Gộp giờ, bảo toàn điện năng, DST|data/processed/hourly.parquet, dst_raw.csv, DATA_CARD.md|
|Ranh giới và chống rò rỉ|MODEL_CARD.md, test_split, test_causality|

7/7 nhóm kỹ thuật có bằng chứng. Đọc và gộp trong 37,09 giây. 35.064 giờ, 370 điểm. Dùng nhãn cuối theo giả định căn cứ biên, giữ số 0 và đỉnh. Không thể phục hồi chính xác giờ đổi mùa từ nguồn. Đề cương chưa xác minh.
