"""Lớp diễn giải sổ học tập. Không thay đổi dữ liệu và dự báo."""
import nbformat as nb
TOPICS={
1:('Đọc và kiểm toán dữ liệu','Đọc tệp phân cách bằng dấu chấm phẩy, phân vị và khoảng cách thời gian.','Mỗi ngày có 24 × 4 = 96 khoảng. Nếu có 8 khoảng cho 2 điểm thì có 16 ô tải. Tỷ lệ 0 bằng số ô 0 chia số ô tải, không tính cột thời gian.','Tệp hợp lệ về lưới chưa chứng minh mọi số 0 đều là nghỉ hoạt động. Giữ dấu vết kiểm toán để đối chiếu sổ 02.'),
2:('Đơn vị, chu kỳ và lịch','Trung bình, độ lệch chuẩn, kW và kWh.','P là công suất, Δt là độ dài khoảng, E là điện năng. Trong ρ(k), k là số giờ trễ, y là tải, ȳ là trung bình, Σ là cộng các mẫu hợp lệ.','Độ trễ ngày và tuần đáng thử. Giữ lưới UCI và tách ảnh hưởng của thay đổi số khách hàng khi đọc xu thế.'),
3:('Biểu diễn và phân nhóm','Khoảng cách Euclid, trung bình theo giờ, nguyên tắc chỉ dùng quá khứ.','xᵢ là hồ sơ điểm i, μ là tâm, J là tổng khoảng cách bình phương, a là khoảng cách trung bình trong cụm và b là khoảng cách trung bình đến cụm khác gần nhất. h là giờ từ 0 đến 23.','K = 5 mô tả hồ sơ. Cần phép loại bỏ riêng để đo lợi ích dự báo, nhất là với cụm đơn.'),
4:('Các mốc so sánh và học máy','Biến đầu vào, biến đích, phần dư, huấn luyện và xác thực.','o là gốc lúc 00h, h là bước từ 1 đến 24, m là chiều dài mùa. y là thực tế, X là ma trận đầu vào, β là hệ số, α là mức phạt Ridge hoặc tốc độ cập nhật mức ETS tùy công thức. η là tốc độ cộng cây.','S24 là đối chứng mạnh. Dùng kết quả xác thực để chọn mô hình, đồng thời kiểm tra ngoại suy ở Ridge.'),
5:('Mạng dự báo cả ngày','Phép nhân ma trận, đạo hàm và tối ưu theo lô.','x là đầu vào, W là trọng số, b là độ lệch, n là số phần tử dự báo. Với x = (1,2), W = (2,−1), b = 1 thì ReLU(Wx+b) = 1.','Mạng CPU đã thực thi. Mã GRU chưa tạo kết quả. Cần theo dõi lỗi điểm mới và sai lệch phân phối trước khi tăng độ sâu.'),
6:('Thiết kế kiểm chứng','Mốc thời gian phát hành, tập giữ lại và so sánh có đối chứng.','n là số cửa sổ, xᵢ là MAE cửa sổ i. Với hai giá trị 4 và 6, trung bình là 5 và độ lệch chuẩn mẫu là √2.','Độ ổn định ngắn hạn không bảo đảm qua mùa. Tách ảnh hưởng nhóm biến trên Ridge khỏi kết luận về cây.'),
7:('Sai số, khoảng và kiểm định','Trị tuyệt đối, phân vị, giả thuyết thống kê, rủi ro kiểm định nhiều lần.','y và ŷ là đo và dự báo, dᵢ là MAE trễ ngày trong lịch sử điểm i. n là số ngày hiệu chỉnh, q là bán kính, k là hạng đánh số từ 1. Δ là chênh lệch theo cặp, p là xác suất đuôi dưới giả thuyết gốc.','Độ bao phủ chưa đạt 80%. Không điều chỉnh trên kỳ kiểm tra. Chênh MAE nhỏ không mặc nhiên có ý nghĩa thực tế.'),
8:('Từ sai số đến quyết định','Độ lệch có dấu, tỷ lệ ngoài khoảng và sự khác nhau giữa công suất với điện năng.','e = ŷ − y. e > 0 là thừa, e < 0 là thiếu. Tỷ trọng lỗi bằng tổng |e| của một điểm chia tổng |e| của tất cả điểm trong ngày.','Ngày lễ là tình huống rủi ro cao. Kiểm tra lịch và tính sẵn sàng của công tơ trước khi diễn giải.')}
GUIDE={
4:'Chuẩn bị đo thời gian, định dạng bảng và cách hiển thị nhận xét. Hàm bang nhận bảng cùng tiêu đề, note nhận kết luận dẫn sang bước tiếp theo.',
5:'Tìm đường dẫn từ thư mục hiện hành. Đọc hàng đầu bằng bộ đọc văn bản để tên trống không bị thay thế. Kết quả là danh sách cột để kiểm tra khi quét.',
7:'Định nghĩa kích thước khối và các bộ đếm. Số tham chiếu dùng để phát hiện sai cấu trúc, không thay cho số đếm thực.',
8:'Hàm kiem_tra_moc đối chiếu mốc trong khối và mốc cuối khối trước. Giữ ranh giới này để không bỏ sót mốc đứt đoạn.',
9:'Hàm cap_nhat_chat_luong nhận ma trận số và bộ đếm. Kiểm tra hữu hạn trước khi tính thống kê để giá trị hỏng không lan sang đặc trưng.',
10:'Hàm cap_nhat_mau giữ ví dụ đầu, cuối và mẫu ngẫu nhiên để đối chiếu cách đọc. Mẫu này không tham gia chia tập.',
11:'Hàm quet_du_lieu duyệt từng khối và ghi vùng tạm theo chuỗi. Nhánh dự phòng xử lý khi bộ đọc số gặp văn bản lạ.',
12:'Hàm tong_hop_tung_chuoi đọc từng điểm từ vùng tạm để tính phân vị, biên số dương và ngoại lệ. Kết quả dùng cho phân tích phân phối.',
13:'Mở vùng lưu tạm, chạy quét và tổng hợp. Khi ra khỏi khối, tài nguyên được thu hồi. Chỉ giữ số liệu cần để tạo bảng và hình.'}
LEGACY={
14:('Đối chiếu kích thước, mẫu đầu, cuối và mẫu kiểm tra','Tách đúng dấu thập phân và thời gian tránh dịch một cột khi đọc.','Xác nhận lưới trước khi tính tải giờ.','Mẫu vài dòng không đại diện phân phối.'),
16:('Phân biệt cột mốc và cột tải','Một mốc làm khóa cho nhiều chuỗi.','Gán đúng kiểu và đơn vị trước khi gộp.','Mã điểm không mô tả ngành nghề.'),
19:('Đo quy mô và độ phân tán theo điểm','Một số đồng hồ có tải nền lớn, làm trung bình gộp nhạy với quy mô.','Đối chiếu cả sai số kW và tỷ lệ.','Trung bình dài hạn che thay đổi theo mùa.'),
21:('Kiểm tra ô thiếu','Một số 0 hữu hạn không được bộ đọc xem là ô thiếu.','Theo dõi riêng số 0 trước hoạt động.','Không có ô trống chưa chứng minh cảm biến luôn chính xác.'),
23:('Kiểm tra khóa thời gian','Mốc lặp sẽ làm một khoảng bị tính nhiều lần.','Chỉ tổng hợp sau khi kiểm tra duy nhất.','Tải bằng nhau tại hai giờ là hợp lệ.'),
25:('Xác định vị trí các đoạn tải bằng 0','Điểm bắt đầu muộn có thể tạo dãy 0 dài ở đầu.','Dùng lần dương đầu làm mốc quan sát và giữ số 0 gốc.','Không xác nhận được ngày ký hợp đồng hoặc sự cố.'),
27:('Đánh dấu giá trị xa phần giữa phân phối','Biên độ lớn có thể đi kèm vận hành theo ca.','Giữ đỉnh để không đánh giá thấp dự phòng.','Hàng rào tứ phân vị không phải nhãn sự cố.'),
29:('Kiểm tra tính liên tục và ngày biên','Nhãn cuối khoảng có thể khiến một ngày lịch thiếu nhãn đầu tiên.','Kiểm tra bốn mẫu trước khi gán giờ.','Không suy ra quy ước vật lý chỉ từ số dòng.'),
31:('Đối chiếu giờ đổi mùa','UCI đã chuẩn hóa số mốc, một số đồng hồ vẫn có tải.','Giữ lưới nguồn và gắn cờ ngày đổi giờ.','Không tách lại được giờ đã gộp.'),
33:('Đọc phân phối trên điểm đã chọn','Tỷ lệ 0 và đỉnh lớn có thể cùng làm phân phối bất đối xứng.','Dùng thêm trung vị và sai số tuyệt đối.','Một đồng hồ không đại diện cả danh mục.'),
35:('So sánh trên cùng phạm vi thời gian','Lịch sử hoạt động khác nhau có thể làm đổi thứ hạng.','Xem cả mức tải và hình dạng chuẩn hóa.','Đây là khảo sát hồi cứu, không dùng để chọn mô hình.'),
37:('So sánh bình quân theo lịch','Lịch hoạt động hoặc thay đổi số điểm có thể tạo chênh lệch.','Kiểm tra trễ ngày, tuần và biến lịch ngoài mẫu.','Thiếu thời tiết và lịch đóng cửa.'),
39:('Đọc tải của các điểm đại diện','Các mức tải nền khác nhau làm biên độ tuyệt đối khác nhau.','So sánh cùng đơn vị và cùng ngày.','Không dùng thang dọc riêng để suy ra tỷ lệ giữa các điểm.'),
41:('Đối chiếu các cặp chuỗi','Cùng lịch có thể khiến hai chuỗi đồng biến.','Xem hồ sơ ngày trước khi phân nhóm.','Tương quan không xác nhận quan hệ nhân quả.'),
43:('Quy đổi một giờ mẫu','Công suất trung bình phải tính trọng số theo thời lượng.','Kiểm tra tổng kWh sau gộp.','Quy tắc này giả định bốn khoảng đều nhau.'),
45:('Đối chiếu những phát hiện chính','Các phép đếm bao phủ cả tệp giúp giảm lệch do lấy mẫu.','Chuyển sang sổ 02 để gộp giờ.','Khảo sát toàn kỳ không được dùng để học tham số.'),
47:('Đo chi phí tính toán','Đọc đĩa và phân vị có chi phí khác nhau.','Giữ cách đọc theo khối khi tái lập.','Thời gian phụ thuộc bộ nhớ đệm và tiến trình nền.')}
def legacy(i,s):
    a,b,c,d=LEGACY[i]
    return f'**Quan sát.** {a}.\n\n**Phân tích.** {s}\n\n**Giải thích.** {b}\n\n**Ý nghĩa nghiệp vụ.** {c}\n\n**Quyết định.** '+{
    14:'Dùng toàn tệp để xác nhận số đếm.',16:'Chỉ đưa cột MT vào phép tính tải.',19:'Chia theo nền 14 ngày khi học.',21:'Không điền trung bình hàng loạt.',23:'Dừng nếu chỉ mục lệch lưới.',25:'Đánh dấu hồ sơ chưa hoạt động.',27:'Báo cả MAE và RMSE.',29:'Gắn nhãn đầu giờ sau khi gộp.',31:'Không tự động đổi sang UTC.',33:'Theo dõi riêng các đỉnh lớn.',35:'Phân cụm trên tiền tố trước tháng 4.',37:'Kiểm chứng bằng mẫu tương lai.',39:'Đối chiếu WAPE theo điểm.',41:'Dùng thêm hình chiếu hai chiều.',43:'So sánh tổng từng đồng hồ.',45:'Đóng băng mốc chia trước khi chọn.',47:'Lưu bảng tổng hợp để tránh đọc lại.'}[i]+f'\n\n**Hạn chế.** {d}'
def first_book(n):
    if any('ML11-TEACHING' in c.source for c in n.cells):return n
    original=n.cells
    cells=[]
    for i,c in enumerate(original):
        if i==0:
            title,prior,math,end=TOPICS[1]
            cells.append(nb.v4.new_markdown_cell(f'<!-- ML11-TEACHING -->\n# {title}\n**Kiến thức cần biết.** {prior}\n\n**Ký hiệu và ví dụ.** {math}\n\n**Mục tiêu.** Xác minh từng mốc, đơn vị và biên hoạt động trước khi gộp. Dữ liệu năm 2014 ở đây chỉ phục vụ kiểm toán hồi cứu.'))
        if c.cell_type=='code':
            msg=GUIDE.get(i)
            if i in LEGACY:
                a,b,action,limit=LEGACY[i]
                msg=f'{a} từ kết quả quét từng khối. {b} Dùng bảng và hình để quyết định bước sau. {action}'
                c.source=f'buoc = {i}\n'+c.source
            if i==4:
                c.source=c.source.replace('def note(noi_dung):','''import sys
sys.path.insert(0,str(next(p for p in (Path.cwd(),*Path.cwd().parents) if (p/'scripts/teaching.py').exists())))
from scripts.teaching import legacy

def note(noi_dung):''').replace('display(Markdown(noi_dung))','display(Markdown(legacy(buoc,noi_dung)))')
            cells.append(nb.v4.new_markdown_cell('**Hướng dẫn đọc mã.** '+msg))
        cells.append(c)
        if i==47:cells.append(nb.v4.new_markdown_cell('**Kết luận và cải thiện.** '+TOPICS[1][-1]+' Bổ sung lịch sự cố khi có nguồn xác minh.'))
    n.cells=cells
    return n
def explain(item,j,plot=False):
    t=item['table']
    s=t[item['metric']]
    target={'mean':'trung bình','MAE':'sai số tuyệt đối trung bình','meters':'số điểm','ACF':'tự tương quan','kW':'tổng công suất','n':'số biến','silhouette':'độ tách cụm','count':'số điểm','validation':'lỗi xác thực','coverage':'độ bao phủ','wins':'số điểm thắng'}[item['metric']]
    contrast=f'{target.capitalize()} cao nhất ở {s.idxmax()} ({s.max():.4f}), thấp nhất ở {s.idxmin()} ({s.min():.4f}), chênh {s.max()-s.min():.4f} {item["unit"]}.'
    if j==10 and plot:
        from scripts.lessons import read
        centers=read('centers').iloc[:,1:25]
        contrast=f'Tải tương đối cao nhất {centers.max().max():.3f} lần nền và thấp nhất {centers.min().min():.3f}, chênh {centers.max().max()-centers.min().min():.3f}.'
    if j==12 and plot:contrast+=f' Chênh xác thực và học cuối kỳ là {s.iloc[-1]-t.train.iloc[-1]:.4f}.'
    reason=['Có thể nhiều điểm hoạt động trùng giờ.','Trễ 24 giờ giữ được dạng tải trong ngày.','Hệ số mức lớn truyền sai số cuối ngày nhanh hơn.','UCI ghi 0 trước khi điểm được tạo.','Giờ mùa hè có thể làm tổng quanh 01h khác thường.','Tự tương quan có thể tăng do số đồng hồ hoạt động cùng tăng.','Quý và ngày lễ không có cùng số ngày quan sát.','Các thống kê bổ sung có thể chứa thông tin trùng nhau.','Độ tách cụm không tăng đơn điệu theo K.','Hồ sơ hẹp của MT_093 có thể tạo một tâm riêng.','Các biến tháng ngoại suy xa miền học có thể gây lệch tuyến tính.','Mạng học trên một quý nên khó khái quát sang thời kỳ khác.','Cấu trúc ngày có thể thay đổi khi chuyển tháng.','Mỗi nhóm biến thay đổi cả hệ số của biến cũ.','Tương tác phi tuyến có thể giúp cây nhận dạng thay đổi theo giờ.','Một số đồng hồ lớn chi phối bình phương sai số.','Dịch chuyển sang kỳ nghỉ có thể làm bán kính cũ quá hẹp.','Nhiều chênh lệch cùng dấu làm tăng tổng hạng theo một hướng.','Quy mô khác nhau có thể khuếch đại sai số kW.','Mức tải lễ giảm mạnh so với ngày liền trước.','Mức bao phủ thấp khiến việc dùng một dự báo điểm có thêm rủi ro.'][j-1]
    return f'**Quan sát.** {item["title"]} · '+('Đọc độ lớn và hình dạng trên cùng trục.' if plot else 'Đối chiếu các hàng trong bảng.')+f'\n\n**Phân tích.** {contrast}\n\n**Giải thích.** {reason}\n\n**Ý nghĩa nghiệp vụ.** {item["comment"]}\n\n**Quyết định.** {item["action"]}\n\n**Hạn chế.** {item["limit"]}'
