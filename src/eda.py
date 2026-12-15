from pathlib import Path
import pandas as pd
import numpy as np
from statsmodels.tsa.stattools import acf,pacf
from src.features import FLAGS,VAL
from src.data import HOURLY

def analyze():
    m=Path('results/metrics')
    m.mkdir(exist_ok=True,parents=True)
    h=pd.read_parquet(HOURLY).iloc[:VAL*24]
    s=h.sum(axis=1).astype('d')
    i=s.index
    frame=pd.DataFrame({'kW':s,'hour':i.hour,'weekday':i.weekday,'month':i.month,'quarter':i.quarter,
                        'season':np.array(['Đông','Xuân','Hạ','Thu'])[(i.month%12)//3],
                        'weekend':(i.weekday>=5).astype(int),'holiday':np.repeat(FLAGS[:VAL],24),
                        'year_month':i.strftime('%Y-%m')})
    for col in frame.columns[1:]:
        frame.groupby(col).kW.agg(['mean','median','std','min','max','count']).to_csv(m/(col+'.csv'))
    table=h.describe().T
    table['variance']=h.var()
    table['IQR']=table['75%']-table['25%']
    table['above_fence']=(h>table['75%']+1.5*table.IQR).sum()
    table.to_csv(m/'descriptive.csv',index_label='customer')
    a=acf(s,nlags=336,fft=True)
    b=pacf(s,nlags=336,method='ldbiased')
    pd.DataFrame(dict(lag=np.arange(337),ACF=a,PACF=b)).to_csv(m/'seasonality.csv',index=False)
    frame.groupby(['weekday','hour']).kW.mean().unstack().to_csv(m/'week_profile.csv')
    dst=s[(i.month.isin([3,10]))&(i.weekday==6)&(i.day>=25)&(i.hour<4)]
    dst.to_frame('kW').to_csv(m/'dst.csv',index_label='hour')
    print('EDA',a[24],a[168],flush=True)
if __name__=='__main__':analyze()
