import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score, davies_bouldin_score,calinski_harabasz_score
from src.data import DAYS,holidays,idx

SEED=110
START=idx('2014-04-01')
VAL=idx('2014-07-01')
CAL=idx('2014-09-01')
TEST=idx('2014-11-01')
FLAGS=holidays()
LAGS=(1,2,7,14)

def profiles(y, end, ids, out=None):
    # Hồ sơ cố định trước ngày đầu có nhãn học có giám sát.
    past=y[:end]
    active=(past.sum(2)>0).cumsum(0)>0
    count=active.sum(0).clip(1)
    mean=past.sum((0,2),dtype='d')/(24*count)
    scale=np.maximum(mean,1).astype('f')
    shape=past.sum(0,dtype='d')/count[:,None]/scale[:,None]
    wk=DAYS[:end].weekday>=5
    def avg(mask):
        return past[mask].sum((0,2),dtype='d')/active[mask].sum(0).clip(1)/24
    var=(past**2).sum((0,2),dtype='d')/count/24-mean**2
    peak=shape[:,17:21].sum(1)/shape.sum(1).clip(1e-6)
    desc=np.column_stack([np.log1p(mean),np.sqrt(var.clip(0))/scale,peak,avg(~wk)/scale,avg(wk)/scale])
    scaler=StandardScaler()
    seen=active[-1]
    z=scaler.fit_transform(shape[seen])
    scores=[]
    models={}
    for k in range(2,min(9,len(ids))):
        m=models[k]=KMeans(k,n_init=15,random_state=SEED).fit(z)
        scores.append([k,m.inertia_,silhouette_score(z,m.labels_),davies_bouldin_score(z,m.labels_),calinski_harabasz_score(z,m.labels_)])
    tab=pd.DataFrame(scores,columns=['K','SSE','silhouette','DB','CH'])
    model=models[int(tab.loc[tab.silhouette.idxmax(),'K'])]
    labels=np.full(len(ids),-1)
    labels[seen]=model.labels_
    if out:
        tab.to_csv(out/'k.csv',index=False)
        pcs=np.full((len(ids),2),np.nan)
        pcs[seen]=PCA(2).fit_transform(z)
        pd.DataFrame(dict(customer=ids,cluster=labels,PC1=pcs[:,0],PC2=pcs[:,1],mean_kw=mean,CV=desc[:,1],peak_share=peak,weekday=desc[:,3],weekend=desc[:,4])).to_csv(out/'clusters.csv',index=False)
        centers=scaler.inverse_transform(model.cluster_centers_)
        table=pd.DataFrame(centers,columns=[f'h{i}' for i in range(24)])
        table['count']=np.bincount(labels[seen])
        table['name']=[f"Đỉnh {p.argmax():02}h · "+('biên độ lớn' if np.ptp(p)>.8 else 'biên độ vừa/nhỏ') for p in centers]
        table.to_csv(out/'centers.csv',index_label='cluster')
    return dict(scale=scale,shape=shape,desc=desc,labels=labels,scaler=scaler,model=model)

def local_scale(y,days):
    return np.maximum(sum(y[days-j].mean(2) for j in range(1,15))/14,1)[:,:,None]

def features(y,days,p):
    # Mọi cửa sổ dừng ngay trước 00h ngày d. Trục d, khách, giờ, đặc trưng.
    s=local_scale(y,days)
    z=np.stack([y[days-lag]/s for lag in LAGS],-1)
    dims=z.shape[:-1]
    parts=[z]
    h=np.arange(24)
    dates=DAYS[days]
    w=dates.weekday.to_numpy()[:,None,None]
    m=dates.month.to_numpy()[:,None,None]
    def add(a):
        parts.append(np.broadcast_to(a,dims)[...,None])
    for a in (h,w,m,(m-1)//3+1,(m%12)//3,w>=5,FLAGS[days,None,None],
              np.sin(h*np.pi/12),np.cos(h*np.pi/12),np.sin(w*2*np.pi/7),np.cos(w*2*np.pi/7),
              np.sin(m*np.pi/6),np.cos(m*np.pi/6)):
        add(np.asarray(a,dtype='f'))
    for width in (1,2,7):
        x=np.concatenate([y[days-j]/s for j in range(1,width+1)],2)
        for fn in (np.mean,np.std,np.min,np.max,np.median):
            add(fn(x,axis=2,keepdims=True))
    for a in p['desc'].T: add(a[:,None].astype('f'))
    add(p['shape'].astype('f'))
    for i in range(p['model'].n_clusters): add((p['labels']==i)[:,None].astype('f'))
    return np.concatenate(parts,-1).astype('f',copy=False)

def baseline(y,d):
    return {'Naive':np.repeat(y[d-1,:,-1:],24,axis=2),'S24':y[d-1],'S168':y[d-7]}

def ets(y,days,alpha=.1,gamma=.15):
    # ETS(A,N,A), chu kỳ 24, khởi tạo bằng ngày đầu, cập nhật sau khi chốt cả ngày.
    level=y[0].mean(1).copy()
    seasonal=y[0]-level[:,None]
    result=[]
    wanted=set(days)
    for d in range(1,max(days)+1):
        if d in wanted: result.append((level[:,None]+seasonal).clip(0))
        for h in range(24):
            error=y[d,:,h]-level-seasonal[:,h]
            level+=alpha*error
            seasonal[:,h]+=gamma*error
    return np.array(result)
