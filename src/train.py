from pathlib import Path
import time, json, joblib, psutil, subprocess, sys, threading
import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from src.data import DAYS,HOURLY,digest,prepare
from src.features import START,VAL,CAL,TEST,SEED,features,profiles,local_scale,baseline,ets
from src.metrics import scores,scale_of,calibrate,evaluate
from src import neural

def monitor(path,stop):
    proc=psutil.Process()
    with path.open('w') as f:
        print('time,rss_MiB,available_MiB,cpu_pct,gpu_pct,total_vram_MiB',file=f)
        while not stop.is_set():
            try:
                gpu=subprocess.check_output(['nvidia-smi','--query-gpu=utilization.gpu,memory.used','--format=csv,noheader,nounits'],text=True,timeout=5).strip()
            except (OSError,subprocess.SubprocessError):gpu=','
            print(time.time(),proc.memory_info().rss/2**20,psutil.virtual_memory().available/2**20,psutil.cpu_percent(),gpu,sep=',',file=f,flush=True)
            stop.wait(4)

def matrix(y,d,p):
    x=features(y,d,p)
    return x.reshape(-1,x.shape[-1]),(y[d]/local_scale(y,d)).ravel()

def predict(model,y,d,p,n):
    out=[]
    for block in np.array_split(d,max(1,int(np.ceil(len(d)/8)))):
        x=features(y,block,p)
        a=model.predict(x.reshape(-1,x.shape[-1])[:,:n])
        out.append(a.reshape(x.shape[:3]).clip(0)*local_scale(y,block))
    return np.concatenate(out).astype('f')

def ridge(alpha):
    return make_pipeline(StandardScaler(),Ridge(alpha=alpha,solver='cholesky'))

def walk(y,ids,m,step):
    rows=[]
    for end in range(VAL-56,VAL,14):
        p=profiles(y,START,ids)
        d=np.arange(end,end+14)
        x,t=matrix(y,np.arange(START,end,step),p)
        r=ridge(100).fit(x,t)
        sc=scale_of(y[:end])
        for name,a in {**baseline(y,d),'Ridge100':predict(r,y,d,p,None)}.items():
            rows.append(dict(model=name,train_from=str(DAYS[START].date()),train_to=str(DAYS[end-1].date()),val_from=str(DAYS[end].date()),val_to=str(DAYS[d[-1]].date()),**scores(y[d],a,sc)))
    df=pd.DataFrame(rows)
    df.to_csv(m/'walk.csv',index=False)
    df.groupby('model').MAE.agg(['mean','std']).to_csv(m/'stability.csv')

def train(smoke=False,backend='cpu'):
    base=Path('results/smoke' if smoke else 'results')
    exp=base/'experiments'
    m=base/'metrics'
    pred=base/'predictions'
    folder=base/'models' if smoke else Path('models')
    for path in (exp,m,pred,folder):path.mkdir(exist_ok=True,parents=True)
    prepare(Path('results/experiments'))
    paths=[Path('src')/(a+'.py') for a in ['data','features','train','metrics','neural']]
    cfg=dict(seed=SEED,backend=backend,smoke=smoke,code={str(a):digest(a) for a in paths},data=digest(HOURLY),
             boundaries=[str(DAYS[i].date()) for i in [START,VAL,CAL,TEST]],selection='minimum validation micro MAE',stride=11 if smoke else 3)
    manifest=exp/'lock.json'
    if manifest.exists():
        old=json.loads(manifest.read_text())
        if old['config']!=cfg:raise RuntimeError('Cấu hình khác bản khóa. Hãy lưu trữ thí nghiệm cũ riêng trước khi chạy.')
        if (pred/'test.npz').exists():
            print('Dùng lại dự báo đã khóa')
            evaluate(base)
            return
    start=time.perf_counter()
    stop=threading.Event()
    threading.Thread(target=monitor,args=(exp/'resources.csv',stop),daemon=True).start()
    h=pd.read_parquet(HOURLY)
    if smoke:h=h.iloc[:,::17]
    ids=h.columns.to_numpy(dtype=str)
    y=h.to_numpy().reshape(-1,24,len(ids)).transpose(0,2,1).copy()
    del h
    p=profiles(y,START,ids,m)
    joblib.dump(p,folder/'profile.joblib')
    sc=scale_of(y[:VAL])
    val=np.arange(VAL,CAL if not smoke else VAL+6)
    days=np.arange(START,VAL,cfg['stride'])
    records=[]
    predictions=baseline(y,val)
    fitted={}
    def log(name,a,secs,params):
        records.append(dict(model=name,seconds=secs,params=str(params),**scores(y[val],a,sc)))
        print(name,round(records[-1]['MAE'],4),round(secs,2),flush=True)
    for name,a in predictions.items():log(name,a,0,'fixed')
    for alpha in [.05,.2]:
        t0=time.perf_counter()
        name=f'ETS{alpha}'
        predictions[name]=ets(y,val,alpha)
        log(name,predictions[name],time.perf_counter()-t0,dict(alpha=alpha,gamma=.15))
    x,t=matrix(y,days,p)
    ablate=[]
    for name,n in [('Lag',4),('Calendar',17),('Rolling',32),('Profile',38),('Cluster',x.shape[1])]:
        t0=time.perf_counter()
        model=ridge(100).fit(x[:,:n],t)
        elapsed=time.perf_counter()-t0
        a=predict(model,y,val,p,n)
        ablate.append(dict(features=name,n=n,seconds=elapsed,**scores(y[val],a,sc)))
        print('ablation',name,ablate[-1]['MAE'],flush=True)
        if name=='Cluster':
            fitted['Ridge100']=model
            predictions['Ridge100']=a
            log('Ridge100',a,elapsed,100)
    pd.DataFrame(ablate).to_csv(m/'ablation.csv',index=False)
    for name,model in [('Ridge1',ridge(1))]+[(f'Hist{leaves}',HistGradientBoostingRegressor(max_iter=4 if smoke else 60,max_leaf_nodes=leaves,learning_rate=.1,early_stopping=False,random_state=SEED)) for leaves in (15,31)]:
        t0=time.perf_counter()
        fitted[name]=model.fit(x,t)
        elapsed=time.perf_counter()-t0
        predictions[name]=predict(model,y,val,p,None)
        log(name,predictions[name],elapsed,model)
    del x,t
    for name,model in fitted.items():joblib.dump(model,folder/(name+'.joblib'))
    nets=['MLP_CPU'] if backend=='cpu' else ['MLP','GRU']
    for name in nets:
        def target(d):return (y[d]/local_scale(y,d)).reshape(-1,24)
        tr=np.arange(START,VAL)
        hist=neural.fit(name,neural.inputs(y,tr),target(tr),neural.inputs(y,val),target(val),folder,2 if smoke else 24)
        hist.to_csv(m/(name+'.csv'),index=False)
        predictions[name]=(neural.infer(name,folder,neural.inputs(y,val)).reshape(y[val].shape).clip(0)*local_scale(y,val))
        log(name,predictions[name],hist.seconds.sum(),dict(best=int(hist.validation.idxmin()+1),batch=512))
    np.savez(pred/'validation.npz',actual=y[val],days=val,**predictions)
    table=pd.DataFrame(records).sort_values('MAE')
    table.to_csv(m/'validation.csv',index=False)
    selected=table.iloc[0].model
    print('Walk forward',flush=True)
    walk(y,ids,m,cfg['stride'])
    def forecast(d):
        res=baseline(y,d)
        for alpha in [.05,.2]:res[f'ETS{alpha}']=ets(y,d,alpha)
        for name,model in fitted.items():res[name]=predict(model,y,d,p,None)
        for name in nets:res[name]=neural.infer(name,folder,neural.inputs(y,d)).reshape(len(d),len(ids),24).clip(0)*local_scale(y,d)
        return res
    cd=np.arange(CAL,TEST if not smoke else CAL+7)
    q={'q_'+k:calibrate(y[cd],a) for k,a in forecast(cd).items()}
    np.savez(folder/'intervals.npz',**q)
    lock=dict(config=cfg,winner=selected,models=records,files={f.name:digest(f) for f in folder.iterdir() if f.is_file()})
    manifest.write_text(json.dumps(lock,indent=2,default=float))
    print('LOCK',selected,flush=True)
    td=np.arange(TEST,len(y) if not smoke else TEST+5)
    data={'p_'+k:a for k,a in forecast(td).items()}
    np.savez(pred/'pending.npz',actual=y[td],days=td,scale=sc,customers=ids,cluster=p['labels'],winner=selected,threshold=np.percentile(y[START:VAL],95,axis=(0,2)),**q,**data)
    (pred/'pending.npz').replace(pred/'test.npz')
    evaluate(base)
    stop.set()
    (exp/'time.json').write_text(json.dumps(dict(seconds=time.perf_counter()-start,peak_MiB=psutil.Process().memory_info().peak_wset/2**20 if hasattr(psutil.Process().memory_info(),'peak_wset') else None)))
    print('DONE',flush=True)

if __name__=='__main__':train('--smoke' in sys.argv,'torch' if '--torch' in sys.argv else 'cpu')
