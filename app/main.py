"""Ứng dụng đọc bản thử nghiệm lịch sử đã khóa."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ui import *
from views import explore,clusters,benchmark,review,library

st.set_page_config(page_title='ML11 Energy Forecasting',page_icon=':material/electric_bolt:',layout='wide')
html('<style>'+(ROOT/'app/style.css').read_text(encoding='utf8')+'</style>')
pages=['Tổng quan','Phân tích dữ liệu','Phân cụm khách hàng','So sánh mô hình','Dự báo 24 giờ','Đánh giá và phân tích lỗi','Giới thiệu và tiến độ']
descriptions=['Theo dõi nhu cầu điện, chất lượng dự báo và những rủi ro cần kiểm tra.','Khám phá lịch sử của một điểm đo theo thời gian và loại ngày.','Nhận diện giờ cao điểm từ hình dạng phụ tải trước tháng 4/2014.','Đối chiếu thứ hạng xác thực và kiểm tra trên cùng đơn vị đo.','Kiểm thử lịch sử lúc 00h tại Bồ Đào Nha. Chưa có dữ liệu trực tiếp cho dự báo tương lai.','Đo độ ổn định, mức bất định và tác động của những ngày đặc biệt.','Từ số đo công suất đến quyết định dự phòng cho ngày kế tiếp.']
with st.sidebar:
    html("""<div class="brand"><svg viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#4F46E5"/><path d="M28 6 11 28h11l-2 14 17-23H26z" fill="white"/><circle cx="37" cy="36" r="4" fill="#67E8F9"/></svg><div><b>ML11</b><small>Energy Forecasting</small></div></div><div class="eyebrow">Không gian phân tích</div>""")
    page=st.radio('Điều hướng',pages,label_visibility='collapsed')
    st.divider()
i=pages.index(page)
html(f'<div class="eyebrow">ML11 &nbsp; / &nbsp; Bồ Đào Nha &nbsp; / &nbsp; {i+1:02}</div>')
st.title(page)
html(f'<div class="sub">{descriptions[i]}</div>')

def overview():
    cards(('Điểm đo',num(audit['customers'],0),'','Số khách hàng ẩn danh của UCI'),('Giờ dữ liệu',num(audit['hours'],0),'giờ','Mỗi giờ gồm bốn khoảng 15 phút'),('Cấu hình',len(test),'','Bao gồm các biến thể của cùng thuật toán'),('MAE',num(r.MAE),'kW','Sai số tuyệt đối trung bình'),('WAPE',num(r.WAPE),'%','Tổng sai số tuyệt đối chia tổng tải, không phải độ chính xác'),('Bao phủ',num(r.coverage),'%','Phần trăm số đo thuộc khoảng danh nghĩa 80%'))
    left,right=st.columns([1.55,1])
    with left.container(border=True):
        st.subheader('Tổng phụ tải theo tháng')
        st.caption('Bình quân theo giờ · tập học từ 01/2011 đến 06/2014')
        df=read('year_month')
        df['Tháng']=pd.to_datetime(df.year_month)
        df['MW']=df['mean']/1000
        b=alt.Chart(df).encode(x=alt.X('Tháng:T',axis=alt.Axis(format='%m/%y'),title=None),y=alt.Y('MW:Q',title='MW'),tooltip=[alt.Tooltip('Tháng:T',format='%m/%Y'),'MW:Q'])
        chart(b.mark_area(color='#EEF2FF')+b.mark_line(color=IND,strokeWidth=2.6),265)
        st.caption(f'Đỉnh {num(df.MW.max())} MW vào {df.year_month[df.MW.idxmax()]}. Tổng tải cũng chịu ảnh hưởng của số điểm hoạt động.')
    with right.container(border=True):
        st.subheader('Sai số kiểm tra')
        st.caption('Năm cấu hình có MAE thấp nhất · kW')
        small=test.nsmallest(5,'MAE')
        b=alt.Chart(small).encode(y=alt.Y('model:N',sort='x',title=None),x=alt.X('MAE:Q',scale=alt.Scale(domain=[0,small.MAE.max()*1.2]),title=None),tooltip=['model','MAE'])
        chart(b.mark_bar(size=22,cornerRadiusEnd=4).encode(color=alt.condition(alt.datum.model==winner,alt.value(IND),alt.value('#A5B4FC')))+b.mark_text(align='left',dx=5,color=SLATE).encode(text=alt.Text('MAE:Q',format='.2f')),265)
        st.caption(f'{winner} được chọn trên xác thực. {small.model.iloc[0]} có MAE kiểm tra thấp nhất.')
    holiday=groups[(groups.model==winner)&(groups.group=='holiday')&(groups.id=='1')].coverage.iloc[0]
    note(f'<b>{winner}</b> giảm {num(100*(1-r.MAE/test.set_index("model").loc["S24","MAE"]))}% MAE so với cùng giờ hôm trước. Bao phủ thấp hơn mục tiêu {num(80-r.coverage)} điểm phần trăm, riêng ngày lễ chỉ đạt {num(holiday)}%.',True)
    st.subheader('Quy trình dự báo')
    flow()
    with st.expander('Tiến độ nghiên cứu'):progress()

def daily():
    data=archive(pred.stat().st_mtime_ns)
    dates=pd.Timestamp('2011-01-01')+pd.to_timedelta(data['days'],unit='D')
    with st.container(key='filters'):
        a,b,c,d=st.columns([1,1.25,1,.9],vertical_alignment='bottom')
        customer=a.selectbox('Điểm đo',customers,index=customers.index('MT_362'))
        day=b.date_input('Ngày phát hành',dates[-7].date(),min_value=dates.min().date(),max_value=dates.max().date(),format='DD/MM/YYYY')
        model=c.selectbox('Mô hình',models,index=models.index(winner))
        requested=d.button('Xem dự báo',type='primary',use_container_width=True)
        if not day:st.info('Chọn ngày trong tập kiểm tra.');return
    df=forecast(data,customer,model,day)
    if requested:st.toast(f'{customer} · {day:%d/%m/%Y} · Đã đối chiếu đủ {len(df)} giờ')
    x=df['Dự báo']
    cards(('Tải trung bình',num(x.mean()),'kW','Trung bình 24 dự báo'),('Đỉnh dự báo',num(x.max()),'kW','Giá trị lớn nhất trong ngày'),('Giờ đạt đỉnh',f'{x.idxmax():02}:00','','Giờ đầu tiên đạt mức tối đa'),('Điện năng',num(x.sum(),1),'kWh','Cộng 24 công suất trung bình nhân một giờ'),('MAE',num(df['Sai số tuyệt đối'].mean()),'kW','Sai số tuyệt đối trung bình của điểm đo trong ngày'))
    with st.container(key='chart'):
        st.subheader(f'{customer}   ·   {day:%d/%m/%Y}   ·   {model}')
        st.caption('Vùng tím nhạt biểu diễn khoảng 80%. Chấm đỏ là số đo ngoài khoảng. Cuộn để thu phóng, nhấp đúp để đặt lại.')
        forecast_chart(df)
    n=int(df['Ngoài khoảng'].sum())
    err=df['Sai lệch']
    note(f'<b>{n}/24 giờ ngoài khoảng.</b> Lệch bình quân {num(err.mean())} kW (dự báo trừ thực đo). Sai số lớn nhất lúc {err.abs().idxmax():02}h, đạt {num(err.abs().max())} kW. '+('Kiểm tra các giờ thiếu dự phòng trước khi lập lịch.' if n else 'Một ngày nằm trong khoảng chưa xác nhận độ bao phủ dài hạn.'),n>0)
    st.subheader('Chi tiết từng giờ · kW')
    table(df)
    csv(df,f'{customer}_{day}_{model}')

def main():
    global winner,models,customers,groups,test,r,audit,pred
    pred=R/'predictions/test.npz'
    audit=read('results/experiments/audit.json')
    lock=read('results/experiments/lock.json')
    winner=lock['winner']
    test=read('test')
    if test.empty:st.info('Chưa có cấu hình được đánh giá.');return
    r=test.set_index('model').loc[winner]
    models=list(test.model)
    customers=list(read('clusters').customer)
    groups=read('groups')
    with st.sidebar:
        html('<span class="pill">Đã tải bản lịch sử</span>')
        st.markdown('**UCI Electricity**  \n2011 – 2014 · 370 điểm đo')
        st.caption(f'Mô hình {winner} · bản {lock["config"]["data"][:8]}')
        st.caption('Tệp dự báo cập nhật lúc '+pd.Timestamp.fromtimestamp(pred.stat().st_mtime).strftime('%H:%M · %d/%m/%Y')+' (giờ máy)')
    if i==0:overview()
    elif i==1:explore(customers)
    elif i==2:clusters()
    elif i==3:benchmark(test,groups,winner)
    elif i==4:daily()
    elif i==5:review(groups,winner)
    else:library()

try:
    main()
    html(f'<span id="ready-{i}"></span>')
except (OSError,ValueError,KeyError,IndexError,EOFError) as error:
    st.error('Không đọc được dữ liệu cho trang này. Kiểm tra bản kết quả và dữ liệu giờ đã lưu.')
    st.caption('Loại lỗi · '+type(error).__name__)
    if st.button('Thử lại'):st.rerun()
