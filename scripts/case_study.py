"""Biểu đồ từ bản kiểm toán v2, không sửa kết quả thực nghiệm."""
from scripts.audit_v2 import AUD,read
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib import rcParams
rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#CBD5E1','axes.labelcolor':'#475569','axes.titleweight':'bold','text.color':'#0F172A'})
ind,cyan,slate='#4F46E5','#0891B2','#0F172A'
def finish(fig,file):
    fig.savefig(AUD/file,dpi=165,bbox_inches='tight',facecolor='white')
    plt.close(fig)
def draw():
    hours=pd.read_csv(AUD/'christmas_hours.csv')
    meters=pd.read_csv(AUD/'christmas_meters.csv').head(5)
    days=pd.read_csv(AUD/'christmas_days.csv')
    fig,axes=plt.subplots(2,2,figsize=(13,7.5),layout='constrained')
    a,b,c,d=axes.flat
    for ax in axes.flat:ax.grid(axis='y',color='#E2E8F0');ax.set_axisbelow(True)
    a.set_title('Tải bình quân mỗi điểm · kW',loc='left')
    a.plot(hours.hour,hours.actual,color=slate,lw=2.4,label='Thực đo')
    a.plot(hours.hour,hours.forecast,color=cyan,lw=2.4,label='Dự báo')
    a.fill_between(hours.hour,hours.lower,hours.upper,color=ind,alpha=.13,label='Trung bình hai cận')
    a.legend(fontsize=9,ncol=3,loc='lower center')
    a.set(xlabel='Giờ ngày 25/12',ylim=(0,850))
    b.set_title('Tỷ lệ nằm trong khoảng · %',loc='left')
    b.bar(hours.hour,hours.coverage,color=ind)
    b.axhline(80,color='#DC2626',ls='--',label='Mục tiêu 80%')
    b.set(xlabel='Giờ ngày 25/12',ylim=(0,100))
    b.legend()
    c.set_title('Trước và sau ngày lễ · kW mỗi điểm',loc='left')
    c.plot(range(len(days)),days.actual,'o-',color=slate,label='Thực đo')
    c.plot(range(len(days)),days.forecast,'o-',color=cyan,label='Dự báo')
    c.axvline(7,color=ind,ls='--')
    c.set_xticks(range(len(days)),[s[-2:] for s in days.date])
    c.set(xlabel='Ngày trong tháng 12/2014')
    c.legend(fontsize=9)
    d.set_title('Tỷ trọng tổng lỗi tuyệt đối ngày 25/12',loc='left')
    d.barh(meters.customer,meters.share,color=ind)
    d.invert_yaxis()
    d.set_xlim(0,15)
    for i,r in meters.iterrows():d.text(r.share+.15,i,f'{r.share:.2f}%',va='center')
    finish(fig,'christmas.png')
    fig,ax=plt.subplots(figsize=(11,4.2))
    ax.set(xlim=(0,12),ylim=(0,4.5))
    ax.axis('off')
    labels=[('01   Đo và kiểm tra','370 chuỗi · 15 phút'),('02   Tổng hợp','4 mẫu → 1 giờ'),('03   Hồ sơ và lịch','43 biến · 5 cụm'),('04   Học và đối chiếu','10 cấu hình'),('05   Chọn trên xác thực','Tháng 7–8 · Hist31'),('06   Hiệu chỉnh','Tháng 9–10 · hạng 50'),('07   Kiểm tra độc lập','Tháng 11–12 · 61 ngày'),('08   Phân tích và demo','24 giờ · hai cận')]
    coords=[(.1+3*j,2.6) for j in range(4)]+[(.1+3*j,.4) for j in reversed(range(4))]
    for i,((x,y),(first,second)) in enumerate(zip(coords,labels)):
        ax.add_patch(FancyBboxPatch((x,y),2.58,1.4,boxstyle='round,pad=.08,rounding_size=.12',edgecolor='#CBD5E1',facecolor='#EEF2FF' if i<4 else '#ECFEFF'))
        ax.text(x+1.29,y+.9,first,ha='center',weight='bold',fontsize=10,color=ind if i<4 else '#155E75')
        ax.text(x+1.29,y+.43,second,ha='center',fontsize=10)
        if i==7:continue
        u,v=coords[i+1]
        start,end=((x+1.3,y-.1),(u+1.3,v+1.5)) if i==3 else (((x+2.65,y+.7),(u-.08,v+.7)) if i<3 else ((x-.07,y+.7),(u+2.65,v+.7)))
        ax.annotate('',end,start,arrowprops=dict(arrowstyle='->',lw=1.5,color=slate))
    finish(fig,'pipeline.png')
    f,ax=plt.subplots(figsize=(9,3.5),layout='constrained')
    stats=read('test').set_index('model').loc[['Hist15','Hist31','ETS0.05','S24','S168','Ridge100','MLP_CPU']]
    ax.barh(stats.index,stats.MAE,color=[ind if n=='Hist31' else '#9AAAF1' for n in stats.index])
    ax.invert_yaxis()
    ax.set(xlim=(0,65),xlabel='MAE kiểm tra (kW)')
    for i,v in enumerate(stats.MAE):ax.text(v+.5,i,f'{v:.2f}',va='center')
    finish(f,'benchmark.png')
if __name__=='__main__':draw()
