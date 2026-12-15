import numpy as np
import pandas as pd
from scipy.stats import wilcoxon
from src.data import DAYS
from src.features import FLAGS

def ratio(a,b):
    return np.divide(a,b,out=np.full_like(a,np.nan,dtype=float),where=np.asarray(b)!=0)

def scale_of(y):
    # Bỏ phần đầu chưa quan sát hoạt động, chỉ dùng cặp trễ ngày trong Train.
    active=(y.sum(2)>0).cumsum(0)>0
    return ratio((abs(y[1:]-y[:-1])*active[:-1,:,None]).sum((0,2),dtype=float),24*active[:-1].sum(0))

def scores(y,p,scale,q=None,axis=None):
    e=p.astype(float)-y
    a=abs(e)
    mse=(e**2).mean(axis)
    scaled=ratio(a,scale[:,None])
    r=dict(MAE=a.mean(axis),MSE=mse,RMSE=np.sqrt(mse),WAPE=100*ratio(a.sum(axis),abs(y).sum(axis,dtype=float)),
           MASE=ratio(np.nansum(scaled,axis),np.isfinite(scaled).sum(axis)),R2=1-ratio(mse,y.var(axis,dtype=float)),bias=e.mean(axis))
    if q is not None:
        lo=(p-q).clip(0)
        hi=p+q
        r.update(coverage=100*((lo<=y)&(y<=hi)).mean(axis),width=(hi-lo).mean(axis),under_pct=100*(e<0).mean(axis),over_pct=100*(e>0).mean(axis))
        r['outside']=100-r['coverage']
    return r

def calibrate(y,p):
    n=len(y)
    k=int(np.ceil(.8*(n+1)))-1
    if k>=n: raise ValueError('Cần thêm ngày hiệu chỉnh')
    return np.partition(abs(y-p),k,axis=0)[k]

def evaluate(root):
    m=root/'metrics'
    d=root/'predictions'
    archive=np.load(d/'test.npz')
    y=archive['actual']
    dates=archive['days']
    scale=archive['scale']
    labels=archive['cluster']
    names=[i[2:] for i in archive.files if i.startswith('p_')]
    rows=[]
    groups=[]
    pairs={}
    for name in names:
        p=archive['p_'+name]
        q=archive['q_'+name]
        r=scores(y,p,scale,q)
        by=pd.DataFrame(scores(y,p,scale,q,(0,2)))
        pairs[name]=by.MAE
        rows.append(dict(model=name,**r,macro_WAPE=by.WAPE.mean(),undefined_WAPE=by.WAPE.isna().sum(),undefined_MASE=by.MASE.isna().sum()))
        def save(kind,ids,vals):
            groups.append(pd.DataFrame(dict(model=name,group=kind,id=ids,**vals)))
        save('customer',archive['customers'],by.to_dict('list'))
        save('horizon',range(1,25),scores(y,p,scale,q,(0,1)))
        save('day',DAYS[dates].strftime('%Y-%m-%d'),scores(y,p,scale,q,(1,2)))
        for c in np.unique(labels):
            j=labels==c
            save('cluster',[c],scores(y[:,j],p[:,j],scale[j],q[j]))
        for kind,mask in [('weekend',DAYS[dates].weekday>=5),('holiday',FLAGS[dates])]:
            for flag in (True,False):
                j=mask==flag
                if j.any():save(kind,[int(flag)],scores(y[j],p[j],scale,q))
        for kind,j in [('peak',slice(17,21)),('low',slice(1,6))]:
            save(kind,[kind],scores(y[:,:,j],p[:,:,j],scale,q[:,j]))
        peaks=y>=archive['threshold'][None,:,None]
        e=(p-y)[peaks]
        save('top5',['train_p95'],dict(MAE=abs(e).mean(),bias=e.mean(),under_pct=100*(e<0).mean()))
    pd.DataFrame(rows).to_csv(m/'test.csv',index=False)
    pd.concat(groups,ignore_index=True).to_csv(m/'groups.csv',index=False)
    winner=str(archive['winner'])
    tests=[]
    for name,a in pairs.items():
        if name==winner:continue
        diff=pairs[winner]-a
        pv=wilcoxon(diff,alternative='two-sided').pvalue if diff.any() else 1.
        tests.append([winner,name,diff.median(),(diff<0).sum(),pv,min(1,pv*(len(names)-1))])
    pd.DataFrame(tests,columns=['selected','other','median_delta','wins','p','bonferroni']).to_csv(m/'wilcoxon.csv',index=False)
