from pathlib import Path
from html import escape
import json
import pandas as pd
import numpy as np
import altair as alt
import streamlit as st

ROOT=Path(__file__).resolve().parents[1]
R=ROOT/'results'
AUD=ROOT/'reports/audit_v2'
IND='#4F46E5'
CYAN='#06B6D4'
SLATE='#263550'
CL=['#64748B',IND,'#0284C7','#D97706','#0D9488','#9333EA']
def html(s):st.markdown(s,unsafe_allow_html=True)
def num(n,dp=2):return f'{n:,.{dp}f}'.translate(str.maketrans(',.','.,'))
def cards(*spec):
    tiles=''
    for label,value,unit,helptext in spec:
        tiles+=f'<div class="tile"><div class="label">{label} <i tabindex="0" aria-label="{escape(helptext)}" data-tip="{escape(helptext)}">i</i></div><strong>{value} <span class="unit">{unit}</span></strong></div>'
    html(f'<div class="metric-grid grid{len(spec)}">{tiles}</div>')
def note(s,warn=False):html(f'<div class="hint {"warn" if warn else ""}">{s}</div>')
def flow():html('<div class="flow">'+' → '.join(f'<b>{s}</b>' for s in ['Đo 15 phút','Tổng hợp giờ','Tạo biến','Dự báo 24 giờ','Hiệu chỉnh','Đối chiếu'])+'</div>')
def table(df):st.dataframe(df.round(4),hide_index=True,use_container_width=True)
def csv(df,name):
    st.download_button('Tải CSV',df.to_csv(index=False).encode('utf-8-sig'),name+'.csv','text/csv',icon=':material/download:')
def chart(obj,height=275):
    st.altair_chart(obj.properties(height=height,background='#FFFFFF').configure_view(stroke=None).configure_axis(gridColor='#EDF2F7',domain=False,ticks=False,labelColor='#475569',titleColor='#475569',labelFontSize=11,titlePadding=11,labelPadding=6,labelOverlap='greedy').configure_legend(orient='top',title=None,labelColor=SLATE),theme=None,use_container_width=True)
def line(df,x,y,color=IND,height=250):
    chart(alt.Chart(df).mark_line(color=color,strokeWidth=2.4).encode(x=alt.X(x,axis=alt.Axis(labelAngle=0)),y=alt.Y(y,scale=alt.Scale(zero=False)),tooltip=[x,y]).interactive(bind_y=False),height)
def bar(df,x,y,h=250):
    chart(alt.Chart(df).mark_bar(color=IND,cornerRadiusTopLeft=4,cornerRadiusTopRight=4).encode(x=alt.X(x,sort=None,axis=alt.Axis(labelAngle=-30)),y=y,tooltip=[x,y]),h)
def cluster_color():
    return alt.Color('Cụm:N',scale=alt.Scale(domain=['Mới','C0','C1','C2','C3','C4'],range=CL))
def cid(i):return 'Mới' if int(i)<0 else 'C'+str(int(i))
@st.cache_data(show_spinner=False,max_entries=25)
def _read(file,version):
    return pd.read_csv(file) if file.suffix=='.csv' else json.loads(file.read_text(encoding='utf8'))
def read(key):
    file=R/'metrics'/(key+'.csv') if '/' not in key else ROOT/key
    return _read(file,file.stat().st_mtime_ns)
@st.cache_data(show_spinner='Đang đọc dữ liệu giờ…',max_entries=4)
def meter(c,version):return pd.read_parquet(ROOT/'data/processed/hourly.parquet',columns=[c])[c]
@st.cache_resource(show_spinner=False,max_entries=1)
def archive(version):
    # Đọc một lần bản dự báo bất biến. Không tải trọng số hay học lại khi chuyển trang.
    with np.load(R/'predictions/test.npz') as z:
        data={k:z[k] for k in z.files}
    for a in data.values():a.flags.writeable=False
    return data
def forecast(data,c,model,day):
    d=list(data['days']).index((pd.Timestamp(day)-pd.Timestamp('2011-01-01')).days)
    i=list(data['customers']).index(c)
    a=data['actual'][d,i]
    p=data['p_'+model][d,i]
    q=data['q_'+model][i]
    lo,hi=(p-q).clip(0),p+q
    return pd.DataFrame({'Giờ':range(24),'Thực tế':a,'Dự báo':p,'Sai lệch':p-a,'Sai số tuyệt đối':abs(p-a),'Cận dưới':lo,'Cận trên':hi,'Ngoài khoảng':(a<lo)|(a>hi)})
def forecast_chart(df):
    base=alt.Chart(df).encode(x=alt.X('Giờ:Q',title='Giờ địa phương',axis=alt.Axis(tickMinStep=1),scale=alt.Scale(domain=[0,23])))
    axis=alt.Y('Cận dưới:Q',title='Công suất (kW)')
    area=base.mark_area(color='#C7D2FE',opacity=.48).encode(y=axis,y2='Cận trên:Q')
    series=base.transform_fold(['Thực tế','Dự báo']).mark_line(strokeWidth=2.8,point=alt.OverlayMarkDef(size=33,filled=True)).encode(y=alt.Y('value:Q',title='Công suất (kW)'),color=alt.Color('key:N',scale=alt.Scale(domain=['Thực tế','Dự báo'],range=[SLATE,CYAN])))
    outside=base.transform_filter(alt.datum['Ngoài khoảng']).mark_circle(size=78,color='#DC2626',stroke='white',strokeWidth=1.4).encode(y='Thực tế:Q')
    near=alt.selection_point(nearest=True,on='pointerover',fields=['Giờ'],empty=False,clear='pointerout')
    rule=base.mark_rule(color='#64748B').encode(opacity=alt.condition(near,alt.value(.6),alt.value(0)),tooltip=['Giờ:Q']+[alt.Tooltip(k+':Q',format=',.2f') for k in ['Thực tế','Dự báo','Cận dưới','Cận trên','Sai lệch']]).add_params(near)
    chart((area+series+outside+rule).interactive(bind_y=False),315)
def progress():
    for name,done,total in [('01  Dữ liệu',7,7),('02  Mô hình',6,6),('03  Thực nghiệm',7,8),('04  Bàn giao',6,8)]:
        st.progress(done/total,text=f'{name}  ·  {done}/{total} nhóm có bằng chứng')
    st.caption('Theo biên bản nội bộ lần đầu. Chưa xác minh thang điểm của giảng viên.')
