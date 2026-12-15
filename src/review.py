"""Phân tích bổ sung trên tập huấn luyện và bản dự báo đã khóa."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
from src.train import matrix,predict
from src.features import profiles,VAL,START,SEED
from src.data import HOURLY,DAYS
from src.metrics import scale_of,scores

def extra_walk():
    m=Path('results/metrics')
    h=pd.read_parquet(HOURLY).iloc[:VAL*24]
    y=h.to_numpy().reshape(-1,24,len(h.columns)).transpose(0,2,1).copy()
    rows=[]
    for end in range(VAL-56,VAL,14):
        d=np.arange(end,end+14)
        p=profiles(y,START,h.columns)
        x,t=matrix(y,np.arange(START,end,3),p)
        model=HistGradientBoostingRegressor(max_iter=60,max_leaf_nodes=31,early_stopping=False,random_state=SEED).fit(x,t)
        a=predict(model,y,d,p,None)
        rows.append(dict(model='Hist31',train_from=str(DAYS[START].date()),train_to=str(DAYS[end-1].date()),val_from=str(DAYS[end].date()),val_to=str(DAYS[d[-1]].date()),**scores(y[d],a,scale_of(y[:end]))))
    old=pd.read_csv(m/'walk.csv')
    combined=pd.concat([old[old.model!='Hist31'],pd.DataFrame(rows)])
    combined.to_csv(m/'walk.csv',index=False)
    combined.groupby('model').MAE.agg(['mean','std']).to_csv(m/'stability.csv')

if __name__=='__main__':extra_walk()
