"""Lưới thời gian địa phương cố định của UCI."""
from pathlib import Path
from time import perf_counter
from datetime import timedelta
from dateutil.easter import easter
import hashlib, json
import numpy as np
import pandas as pd

RAW = Path("data/raw/LD2011_2014.txt")
HOURLY = Path("data/processed/hourly.parquet")
DAYS = pd.date_range("2011-01-01", "2014-12-31")
def idx(day):
    return DAYS.get_loc(day)

def digest(path):
    with open(path, 'rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def holidays():
    dates = []
    for y in DAYS.year.unique():
        e = easter(y)
        fixed = ['01-01','04-25','05-01','06-10','08-15','12-08','12-25']
        dates.extend([e, e-timedelta(days=2)])
        if y < 2013:
            fixed += ['10-05','11-01','12-01']
            dates.append(e+timedelta(days=60))
        dates.extend(pd.Timestamp(f'{y}-{m}').date() for m in fixed)
    return np.isin(DAYS.date, dates)

def aggregate(df, start):
    expected = pd.date_range(start,periods=len(df)+1,freq="15min")[1:]
    if len(df)%4 or not df.index.equals(expected):
        raise ValueError('Sai lưới 15 phút hoặc thiếu khoảng')
    x = df.to_numpy(dtype='float64')
    if not np.isfinite(x).all() or (x<0).any():
        raise ValueError('Số đo không hợp lệ')
    return pd.DataFrame(x.reshape(-1,4,x.shape[1]).mean(1).astype('f'), index=expected[3::4]-pd.Timedelta(hours=1),columns=df.columns)

def prepare(out, smoke=False):
    t=perf_counter()
    out.mkdir(exist_ok=True,parents=True)
    target=out/'hourly.parquet' if smoke else HOURLY
    meta=out/'audit.json'
    key=digest(RAW)+digest(Path(__file__))
    if meta.exists() and target.exists():
        old=json.loads(meta.read_text())
        if old['key']==key and digest(target)==old['parquet']:
            return
    chunks=[]
    zeros=0
    n=0
    for df in pd.read_csv(RAW,sep=';',decimal=',',index_col=0,parse_dates=[0],chunksize=2048):
        if list(df)!=[f'MT_{j:03}' for j in range(1,371)]:
            raise ValueError('Sai tiêu đề')
        if smoke: df=df.iloc[:,:12]
        if not n:
            first=str(df.index[0])
            energy=np.zeros(len(df.columns))
            onset=np.full(len(df.columns),-1)
        a=df.to_numpy()
        pos=a>0
        fresh=(onset<0)&pos.any(0)
        onset[fresh]=n+pos.argmax(0)[fresh]
        zeros+=int((a==0).sum())
        energy+=a.sum(0)/4
        chunks.append(aggregate(df,DAYS[0]+pd.Timedelta(minutes=n*15)))
        n+=len(df)
        if smoke and n>=4096: break
    h=pd.concat(chunks)
    if not smoke and n!=len(DAYS)*96: raise ValueError('Thiếu ngày')
    err=np.abs(h.to_numpy().sum(0,dtype='d')-energy)
    np.testing.assert_allclose(h.to_numpy().sum(0,dtype='d'),energy,rtol=1e-6)
    h.to_parquet(target)
    pd.DataFrame(dict(customer=h.columns,first_nonzero=DAYS[0]+pd.to_timedelta((onset+1)*15,unit='min'),initial_zeros=onset,example_kw=h.iloc[0].values,kwh=energy)).to_csv(out/'meters.csv',index=False)
    meta.write_text(json.dumps(dict(key=key,sha256=key[:64],parquet=digest(target),rows=n,columns=len(h.columns)+1,customers=len(h.columns),first=first,last=str(df.index[-1]),hours=len(h),zeros=zeros,initial_zeros=int(onset.sum()),late_day=int((onset>=96).sum()),invalid=0,duplicates=0,gaps=0,kWh=float(energy.sum()),max_abs_kWh=float(err.max()),seconds=perf_counter()-t),indent=2))
    print(meta.read_text(),flush=True)

if __name__=='__main__':
    prepare(Path('results/smoke'),True)
    prepare(Path('results/experiments'))
