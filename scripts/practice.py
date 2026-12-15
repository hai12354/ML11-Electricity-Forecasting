"""Các ô tính tay đối chiếu kết quả đã lưu."""
PRACTICE={
2:"""# Đối chiếu một giờ thật với bốn khoảng đo.
import pandas as pd
from src.data import RAW, HOURLY, DAYS, aggregate
raw = pd.read_csv(RAW, sep=';', decimal=',', index_col=0, parse_dates=[0], nrows=4)
point = raw.mean().idxmax()
kw = aggregate(raw,DAYS[0])[point].iloc[0]
saved = pd.read_parquet(HOURLY,columns=[point]).iloc[0,0]
assert kw == saved
note(f'{point} có trung bình cao nhất trong giờ đầu, {kw:,.2f} kW. Tổng bốn số là {raw[point].sum():,.2f}. Cần chia bốn để không phóng đại tải.')""",
3:"""# Xem bằng chứng chọn K và hình chiếu khách hàng.
from scripts.publish import extra_figures
from scripts.lessons import read
extra_figures()
display(Image(filename=str(F/'pca.png'),width=810))
k = read('k').set_index('K')
best = k.silhouette.idxmax()
note(f'**Quan sát.** Đường khuỷu tay và hình chiếu hai chiều. **Phân tích.** SSE giảm từ {k.SSE.max():.1f} xuống {k.SSE.min():.1f}, chênh {k.SSE.max()-k.SSE.min():.1f}. **Giải thích.** Nhiều tâm cho phép chia nhỏ hơn. **Ý nghĩa nghiệp vụ.** Chia quá nhỏ khó theo dõi. **Quyết định.** Chọn K = {best} theo độ tách {k.silhouette.max():.4f}. **Hạn chế.** Phép chiếu mất thông tin.')""",
4:"""# Tính lại MAE từ dự báo xác thực ở đơn vị kW.
import numpy as np
with np.load('results/predictions/validation.npz') as f:
    errors = {name: np.abs(f[name]-f['actual']).mean(dtype=float)
              for name in ('S24','Ridge100','Hist31')}
note(f"Hist31 đạt {errors['Hist31']:.2f} kW, chênh {errors['S24']-errors['Hist31']:.2f} kW so với S24. Đối chiếu bảng chọn trước khi mở tập cuối.")""",
5:"""# Đọc trọng số của mạng đã huấn luyện trong dự án.
import joblib
model = joblib.load('models/MLP_CPU.joblib')
shapes = [matrix.shape for matrix in model.coefs_]
assert shapes[-1][1] == 24
count = sum(matrix.size for matrix in model.coefs_ + model.intercepts_)
note(f'Các ma trận có kích thước {shapes}. Có {count:,} tham số gồm cả độ lệch. So sánh đường lỗi để kiểm tra khả năng khái quát.')""",
6:"""# Kiểm tra ranh giới ở từng lần mở rộng.
from scripts.lessons import read
import pandas as pd
folds = read('walk').query("model == 'Hist31'")
assert (pd.to_datetime(folds.train_to) < pd.to_datetime(folds.val_from)).all()
display(folds[['train_from','train_to','val_from','val_to','MAE']])
note(f'**Quan sát.** Bốn kỳ liên tiếp. **Phân tích.** Lượt bắt đầu {folds.loc[folds.MAE.idxmax(),"val_from"]} khó nhất ({folds.MAE.max():.2f} kW), hơn mức {folds.MAE.min():.2f} là {folds.MAE.max()-folds.MAE.min():.2f} kW. **Giải thích.** Có thể do chuyển tháng. **Ý nghĩa nghiệp vụ.** Cần theo dõi tuần khó. **Quyết định.** Kiểm tra sự kiện lịch. **Hạn chế.** Các tập học có giao nhau.')""",
7:"""# Đếm trực tiếp số giờ trong khoảng, kể cả điểm chạm biên.
import numpy as np
with np.load('results/predictions/test.npz') as f:
    pred, q, actual = f['p_Hist31'], f['q_Hist31'], f['actual']
    inside = (np.maximum(0,pred-q)<=actual) & (actual<=pred+q)
note(f'{inside.sum():,}/{inside.size:,} giá trị được bao phủ. Thiếu {80-100*inside.mean():.2f} điểm phần trăm so với mục tiêu. Không sửa bán kính bằng tập cuối.')""",
8:"""# Xem dự báo đã lưu của một điểm lớn vào ngày lễ.
from scripts.publish import extra_figures
from scripts.lessons import read
extra_figures()
d = read('demo')
display(Image(filename=str(F/'demo.png'),width=810))
gap = d.prediction-d.actual
note(f'**Quan sát.** MT_362 ngày 25/12. **Phân tích.** Lỗi tuyệt đối cao nhất lúc {gap.abs().idxmax()}h, {gap.abs().max():,.1f} kW, thấp nhất {gap.abs().min():,.1f} kW, chênh {gap.abs().max()-gap.abs().min():,.1f} kW. **Giải thích.** Lịch nghỉ có thể làm giảm tải. **Ý nghĩa nghiệp vụ.** Độ lệch {gap.mean():+,.1f} kW gợi ý đặt dư. **Quyết định.** So với ngày liền trước. **Hạn chế.** Chưa biết lịch thực của điểm đo.')"""
}
